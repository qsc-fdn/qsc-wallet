# coding=utf-8
# Distributed under the MIT software license, see the accompanying
# file LICENSE or http://www.opensource.org/licenses/mit-license.php.
"""QSC wallet: create, import and spend from a quantum-safe wallet.

Keys never leave the browser. The server only talks to the node's public gRPC
API: it prepares unsigned transactions, derives addresses from public keys and
broadcasts the signed transaction the browser hands back.
"""
import argparse
import base64
import hmac
import os
import secrets
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode

import grpc
from flask import Flask, Response, jsonify, request
from waitress import serve

from qsc.core.Wallet import Wallet
from qsc.core import chainid
from qsc.core.txs.Transaction import Transaction
from qsc.crypto.address import address_from_pk as stateless_address_from_pk, \
    address_from_string, address_to_string
from qsc.crypto.slhdsa import SCHEMES as SLHDSA_SCHEMES
from qsc.generated import qsc_pb2, qsc_pb2_grpc
from qsc_wallet import i18n
from qsc_wallet.ui import (STYLE, WALLET_IMPORT_JS, WALLET_PRIVATE_KEY_JS,
                           WALLET_TABS_JS, WALLET_TRANSFER_JS)

CREATE_SCHEMES = tuple(s for s in ('ml_dsa_44', 'ml_dsa_65', 'ml_dsa_87',
                                   'slh_dsa_sha2_256s')
                       if s in SLHDSA_SCHEMES)

ASSETS = ('qsc_pq.js', 'sphincs.js', 'wallet_crypto.js')

RPC_TIMEOUT = int(os.environ.get('QSC_RPC_TIMEOUT', '60'))
RPC_RETRIES = int(os.environ.get('QSC_RPC_RETRIES', '3'))
TRANSIENT_RPC = {grpc.StatusCode.DEADLINE_EXCEEDED, grpc.StatusCode.UNAVAILABLE,
                 grpc.StatusCode.RESOURCE_EXHAUSTED}


def rpc_call(fn, *args, **kwargs):
    kwargs.setdefault('timeout', RPC_TIMEOUT)
    last = None
    for attempt in range(RPC_RETRIES):
        try:
            return fn(*args, **kwargs)
        except grpc.RpcError as exc:
            last = exc
            if exc.code() not in TRANSIENT_RPC:
                raise
            if attempt + 1 < RPC_RETRIES:
                time.sleep(0.75 * (attempt + 1))
    raise last


def _escape(value):
    from html import escape
    return escape(str(value))


def _qsc(value):
    try:
        return '%.4f QSC' % (int(value) / 1e9)
    except (TypeError, ValueError):
        return str(value)


def _decode_address(text):
    text = text.strip()
    if text.lower().startswith('q'):
        text = text[1:]
    address = bytes.fromhex(text)
    if len(address) not in (32, 64):
        raise ValueError('address must be 32 or 64 bytes')
    return address


def fetch_address(stub, address_text):
    """Balance and staking state of one address, as shown next to the keys."""
    address = _decode_address(address_text)
    state = stub.GetOptimizedAddressState(
        qsc_pb2.GetAddressStateReq(address=address), timeout=RPC_TIMEOUT).state
    return {
        'address': address_to_string(address),
        'balance': _qsc(state.balance),
        'nonce': state.nonce,
        'staked': _qsc(state.staked_balance),
        'unbonding': _qsc(state.unbonding_balance),
        'unbonding_height': state.unbonding_height,
        'tx_count': state.transaction_hash_count,
    }


def _request_language():
    forced = str(request.args.get('lang') or '').lower()[:2]
    if forced in i18n.LANGUAGES:
        return forced
    stored = str(request.cookies.get('qsc-lang') or '').lower()[:2]
    if stored in i18n.LANGUAGES:
        return stored
    return request.accept_languages.best_match(list(i18n.LANGUAGES)) or 'en'


def _language_href(lang):
    query = [(key, value) for key, value in request.args.items() if key != 'lang']
    query.append(('lang', lang))
    return request.path + '?' + urlencode(query)


def _layout(body):
    lang = _request_language()
    parts = [
        '<!doctype html><html lang="%s" data-theme="dark"><head><meta charset="utf-8">'
        % i18n.LANGUAGE_HTML[lang],
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>QSC Wallet</title>',
        '<style>', STYLE, '</style>',
        '<script>(function(){try{var t=localStorage.getItem("qsc-theme");'
        'if(t){document.documentElement.dataset.theme=t;}}catch(e){}})();</script>',
        '</head><body><div class="main">',
        '<header class="topbar"><div class="page-title">',
        '<span class="eyebrow">Quantum Safe Coin</span><h1>Wallet</h1></div>',
        '<div class="tools">',
        '<a class="icon-btn lang-switch" href="%s" title="Switch language">%s</a>' % (
            _escape(_language_href('en' if lang == 'zh' else 'zh')),
            'EN' if lang == 'zh' else '中文'),
        '<button class="icon-btn" id="theme-toggle" type="button" aria-label="Toggle theme">',
        '<svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/>'
        '<path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4'
        'M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/></svg>',
        '<svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M21 13.2A8.5 8.5 0 1 1 10.8 3 7 7 0 0 0 21 13.2z"/></svg>',
        '</button></div></header><main class="content">', body, '</main>',
        '<footer class="footer"><span>QSC Wallet · keys stay in your browser</span>'
        '<span>Signing happens locally</span></footer></div>',
        '<script>(function(){var root=document.documentElement;'
        'var btn=document.getElementById("theme-toggle");if(!btn){return;}'
        'btn.addEventListener("click",function(){var next='
        'root.getAttribute("data-theme")==="light"?"dark":"light";'
        'root.setAttribute("data-theme",next);'
        'try{localStorage.setItem("qsc-theme",next);}catch(e){}});})();</script>',
        '</body></html>',
    ]
    return ''.join(parts)


def _create_pane(csrf_token):
    return ('<div class="section-head"><h2>Create wallet</h2>'
            '<p>Generates a wallet and downloads it. It is not stored on the server.</p></div>'
            '<form class="lookup form-grid" method="post" action="/wallet/create">'
            '<div class="field"><label for="create-scheme">Signature scheme</label>'
            '<select id="create-scheme" name="scheme">%s</select></div>'
            '<div class="field"><label for="create-passphrase">Passphrase (optional)</label>'
            '<input id="create-passphrase" type="password" name="passphrase" '
            'placeholder="Encrypt the wallet file"></div>'
            '<input type="hidden" name="csrf" value="%s">'
            '<button type="submit">Create &amp; download</button></form>'
            '<p class="muted">Back up the downloaded file and passphrase.</p>' % (
                ''.join('<option value="%s">%s</option>' % (scheme, scheme)
                        for scheme in CREATE_SCHEMES),
                csrf_token))


def _import_pane():
    return ('<div class="section-head"><h2>Import wallet</h2>'
            '<p>Parsed in your browser; keys are never uploaded or stored.</p></div>'
            '<label class="file-drop" for="wallet-import">'
            '<input type="file" id="wallet-import" accept=".json,application/json">'
            '<span>Choose a wallet.json file</span></label>'
            '<div class="field"><label for="wallet-import-passphrase">'
            'Wallet passphrase (encrypted files only)</label>'
            '<input id="wallet-import-passphrase" type="password" autocomplete="off" '
            'placeholder="Leave blank for unencrypted wallets"></div>'
            '<div class="or-divider"><span>or import a private key</span></div>'
            '<div class="field"><label for="wallet-private-key">Secret key (hex)</label>'
            '<textarea id="wallet-private-key" rows="3" spellcheck="false" '
            'autocomplete="off" placeholder="Paste the hex secret key (hexseed)"></textarea></div>'
            '<button class="btn" id="wallet-private-key-import" type="button">'
            'Import private key</button>'
            '<div id="wallet-private-key-result" class="muted"></div>'
            '<div id="wallet-import-result"></div>'
            '<script src="/assets/wallet_crypto.js"></script>'
            '<script src="/assets/sphincs.js"></script>'
            '<script>' + WALLET_IMPORT_JS + '</script>'
            '<script>' + WALLET_PRIVATE_KEY_JS + '</script>')


def _transfer_pane():
    return ('<div class="section-head"><h2>Transfer</h2>'
            '<p>Sign &amp; send from an imported ML-DSA or SLH-DSA wallet. '
            'Signing happens in your browser.</p></div>'
            '<form class="lookup form-grid" id="transfer-form">'
            '<div class="field"><label for="transfer-address">From address</label>'
            '<select id="transfer-address"></select></div>'
            '<div class="field"><label for="transfer-to">Recipient</label>'
            '<input id="transfer-to" placeholder="Q..."></div>'
            '<div class="field"><label for="transfer-amount">Amount (QSC)</label>'
            '<input id="transfer-amount" placeholder="0.00"></div>'
            '<div class="field"><label for="transfer-fee">Fee (QSC)</label>'
            '<input id="transfer-fee" placeholder="Optional"></div>'
            '<div class="field"><label for="transfer-passphrase">'
            'Wallet passphrase (encrypted)</label>'
            '<input id="transfer-passphrase" type="password" autocomplete="off" '
            'placeholder="Only for encrypted wallets"></div>'
            '<button type="submit">Sign &amp; send</button></form>'
            '<div id="transfer-result" class="muted"></div>'
            '<script src="/assets/qsc_pq.js"></script>'
            '<script>' + WALLET_TRANSFER_JS + '</script>')


def create_app(stub):
    app = Flask(__name__)
    csrf_token = secrets.token_urlsafe(32)

    @app.after_request
    def localize_response(response):
        lang = _request_language()
        if str(request.args.get('lang') or '').lower()[:2] in i18n.LANGUAGES:
            response.set_cookie('qsc-lang', lang, max_age=31536000, samesite='Lax')
        if response.mimetype == 'text/html' and response.get_data(as_text=False):
            response.set_data(i18n.localize_document(
                response.get_data(as_text=True), lang))
        return response

    @app.route('/')
    def wallet():
        tabs = ('<div class="wallet-tabs" role="tablist">'
                '<button class="wallet-tab active" type="button" data-wallet-tab="create">'
                'Create</button>'
                '<button class="wallet-tab" type="button" data-wallet-tab="import">'
                'Import</button>'
                '<button class="wallet-tab" type="button" data-wallet-tab="transfer">'
                'Transfer</button>'
                '</div>')
        body = (tabs +
                '<div class="wallet-panes">'
                '<section class="card wallet-pane active" data-wallet-pane="create">'
                + _create_pane(csrf_token) + '</section>'
                '<section class="card wallet-pane" data-wallet-pane="import">'
                + _import_pane() + '</section>'
                '<section class="card wallet-pane" data-wallet-pane="transfer">'
                + _transfer_pane() + '</section>'
                '</div>'
                '<script>' + WALLET_TABS_JS + '</script>')
        return _layout(body)

    @app.route('/favicon.ico')
    def favicon():
        return Response(status=204)

    @app.route('/assets/<name>')
    def asset(name):
        if name not in ASSETS:
            return Response('/* not found */', status=404,
                            mimetype='application/javascript')
        path = Path(__file__).resolve().with_name('assets') / name
        if not path.is_file():
            return Response('/* missing %s */' % name, status=404,
                            mimetype='application/javascript')
        return Response(path.read_bytes(), mimetype='application/javascript',
                        headers={'Cache-Control': 'public, max-age=86400'})

    @app.route('/wallet/create', methods=['POST'])
    def wallet_create():
        if not hmac.compare_digest(request.form.get('csrf', ''), csrf_token):
            return _layout('<div class="banner">Invalid CSRF token.</div>'), 403
        scheme = request.form.get('scheme', 'ml_dsa_44')
        if scheme not in CREATE_SCHEMES:
            return _layout('<div class="banner">Unsupported signature scheme.</div>'), 400
        passphrase = request.form.get('passphrase', '')
        try:
            with tempfile.TemporaryDirectory() as tmp:
                path = os.path.join(tmp, 'wallet.json')
                wallet = Wallet(path)
                wallet.add_new_address(0, scheme)
                if passphrase:
                    wallet.encrypt(passphrase)
                wallet.save()
                with open(path, 'rb') as wallet_file:
                    payload = wallet_file.read()
        except Exception as exc:
            return _layout('<div class="banner">Wallet creation failed: %s</div>'
                           % _escape(exc)), 500
        filename = 'qsc-wallet-%s.json' % datetime.now(timezone.utc).strftime('%Y%m%d-%H%M%S')
        return Response(payload, mimetype='application/json',
                        headers={'Content-Disposition': 'attachment; filename="%s"' % filename,
                                 'Cache-Control': 'no-store'})

    @app.route('/api/wallet/addresses', methods=['POST'])
    def wallet_addresses():
        try:
            data = request.get_json(force=True) or {}
            addresses = data.get('addresses') or []
            if not isinstance(addresses, list):
                raise ValueError('addresses must be a list')
            results = []
            for value in addresses[:200]:
                try:
                    results.append(fetch_address(stub, str(value)))
                except Exception as exc:
                    results.append({'address': str(value), 'error': str(exc)})
            return jsonify({'results': results})
        except Exception as exc:
            return jsonify({'error': str(exc)}), 400

    @app.route('/api/wallet/address-from-pk', methods=['POST'])
    def wallet_address_from_pk():
        try:
            data = request.get_json(force=True) or {}
            pk = bytes.fromhex(str(data.get('pk', '')))
            if len(pk) not in (64, 1312, 1952, 2592):
                raise ValueError('unsupported public-key length')
            return jsonify({'address': address_to_string(stateless_address_from_pk(pk))})
        except Exception as exc:
            return jsonify({'error': str(exc)}), 400

    @app.route('/api/transfer/prepare', methods=['POST'])
    def transfer_prepare():
        try:
            data = request.get_json(force=True) or {}
            pk = bytes.fromhex(str(data.get('pk', '')))
            if len(pk) not in (64, 1312, 1952, 2592):
                raise ValueError('unsupported public key size')
            to_addr = address_from_string(str(data.get('to', '')))
            amount = int(data.get('amount', 0))
            fee = int(data.get('fee', 0))
            if amount <= 0:
                raise ValueError('amount must be positive')
            if fee < 0:
                raise ValueError('fee must be >= 0')
            from_addr = stateless_address_from_pk(pk)
            given_from = data.get('from')
            if given_from and address_from_string(str(given_from)) != from_addr:
                raise ValueError('from address does not match the public key')
            info = stub.GetNodeState(qsc_pb2.GetNodeStateReq(), timeout=RPC_TIMEOUT).info
            base_fee = int(getattr(info, 'base_fee', 0) or 0)
            req = qsc_pb2.TransferCoinsReq(master_addr=b'', addresses_to=[to_addr],
                                           amounts=[amount], fee=fee,
                                           message_data=b'', xmss_pk=pk)
            resp = rpc_call(stub.TransferCoins, req)
            tx = Transaction.from_pbdata(resp.extended_transaction_unsigned.tx)
            if base_fee and int(tx.fee) < base_fee * int(tx.size):
                req.fee = base_fee * int(tx.size)
                resp = stub.TransferCoins(req, timeout=RPC_TIMEOUT)
                tx = Transaction.from_pbdata(resp.extended_transaction_unsigned.tx)
            state = rpc_call(stub.GetAddressState,
                             qsc_pb2.GetAddressStateReq(address=from_addr)).state
            tx._data.nonce = int(state.nonce) + 1
            height = int(info.block_height) + 1
            chain_id = chainid.signing_chain_id(height)
            signable = tx.get_signable_hash(chain_id)
            return jsonify({
                'tx': base64.b64encode(tx.pbdata.SerializeToString()).decode('ascii'),
                'hash': signable.hex(),
                'from': address_to_string(from_addr),
                'nonce': int(tx.nonce),
                'fee': int(tx.fee),
                'size': int(tx.size),
                'base_fee': base_fee,
            })
        except Exception as exc:
            return jsonify({'error': str(exc)}), 400

    @app.route('/api/transfer/submit', methods=['POST'])
    def transfer_submit():
        try:
            data = request.get_json(force=True) or {}
            pb = qsc_pb2.Transaction()
            pb.ParseFromString(base64.b64decode(str(data.get('tx', ''))))
            tx = Transaction.from_pbdata(pb)
            tx._data.signature = bytes.fromhex(str(data.get('signature', '')))
            info = stub.GetNodeState(qsc_pb2.GetNodeStateReq(), timeout=RPC_TIMEOUT).info
            height = int(info.block_height) + 1
            chain_id = chainid.signing_chain_id(height)
            tx._data.transaction_hash = tx.generate_txhash(chain_id)
            resp = rpc_call(stub.PushTransaction,
                            qsc_pb2.PushTransactionReq(transaction_signed=tx.pbdata))
            code = qsc_pb2.PushTransactionResp.ResponseCode.Name(resp.error_code)
            return jsonify({'code': code, 'description': resp.error_description,
                            'txhash': bytes(resp.tx_hash).hex()})
        except Exception as exc:
            return jsonify({'error': str(exc)}), 400

    return app


def parse_arguments():
    parser = argparse.ArgumentParser(description='QSC wallet (keys stay in the browser)')
    parser.add_argument('--rpc-host', default='127.0.0.1')
    parser.add_argument('--rpc-port', type=int, default=19009)
    parser.add_argument('--bind', default='127.0.0.1')
    parser.add_argument('--port', type=int, default=8090)
    return parser.parse_args()


def main():
    args = parse_arguments()
    from qsc.core.misc.grpc_config import channel
    channel = channel('%s:%d' % (args.rpc_host, args.rpc_port))
    app = create_app(qsc_pb2_grpc.PublicAPIStub(channel))
    serve(app, host=args.bind, port=args.port)


if __name__ == '__main__':
    main()
