# QSC wallet

Create, import and spend from a QSC wallet. Keys never leave the browser: the
page generates and parses wallets locally, signs transfers with the ML-DSA or
SLH-DSA implementation shipped as a JS asset, and the server only prepares the
unsigned transaction and relays the signed one to the node's public gRPC API.

The wallet used to live on the explorer's `/wallet` page. The explorer keeps a
read-only address view; everything that touches keys moved here.

## Layout

```
src/qsc_wallet/app.py     Flask app, JSON API, CLI (python -m qsc_wallet)
src/qsc_wallet/ui.py      stylesheet and browser wallet/signing scripts
src/qsc_wallet/i18n.py    Chinese localisation applied at the response boundary
src/qsc_wallet/assets/    ML-DSA (qsc_pq.js), SLH-DSA (sphincs.js), wallet crypto
tests/test_wallet.py      page/API/CSRF tests against a mocked gRPC stub
```

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Create, import and transfer, one tab each |
| `POST /wallet/create` | Generates a wallet and returns it as a download (CSRF-checked) |
| `POST /api/transfer/prepare` | Builds the unsigned transaction, returns its signable hash |
| `POST /api/transfer/submit` | Attaches the browser's signature and pushes it to the node |
| `POST /api/wallet/addresses` | Balances for the addresses an imported wallet holds |
| `POST /api/wallet/address-from-pk` | Derives the Q address from a public key |
| `/assets/<name>` | `qsc_pq.js`, `sphincs.js`, `wallet_crypto.js` |

Wallet creation writes nothing to disk: the file is generated in a temporary
directory and returned in the response body.

## Dependency on the node package

Wallet files are produced with the node's `Wallet` class and transfers with its
transaction classes, so `qsc` must be importable. It is not on a package index:

```sh
python -m venv .venv && . .venv/bin/activate
pip install -e ../QSC_node -e '.[test]'
```

## Run

```sh
qsc-wallet --rpc-host 127.0.0.1 --rpc-port 19009 --port 8090
# or
PYTHONPATH=src python -m qsc_wallet --rpc-port 19009 --port 8090
```

The app talks to the node's public API on loopback by default, which is the same
API a public explorer uses. `?lang=zh` (or the `qsc-lang` cookie, or
`Accept-Language`) switches the UI to Chinese.

## Tests

```sh
python -m pytest -q
```
