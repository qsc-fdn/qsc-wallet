# coding=utf-8
# Distributed under the MIT software license, see the accompanying
# file LICENSE or http://www.opensource.org/licenses/mit-license.php.
import re
import tempfile
from unittest import TestCase
from unittest.mock import Mock

from qsc.crypto.address import address_to_string
from qsc_wallet.app import create_app

ADDRESS = address_to_string(bytes.fromhex('11' * 64))


class TestWallet(TestCase):
    def _stub(self):
        stub = Mock()
        response = Mock()
        response.state = Mock(balance=1500000000, nonce=4, staked_balance=0,
                              unbonding_balance=0, unbonding_height=0,
                              transaction_hash_count=3)
        stub.GetOptimizedAddressState.return_value = response
        return stub

    def _client(self, stub=None):
        app = create_app(stub or self._stub())
        app.testing = True
        return app.test_client()

    def test_page_offers_create_import_and_transfer(self):
        page = self._client().get('/')
        self.assertEqual(200, page.status_code)
        for pane in (b'data-wallet-pane="create"', b'data-wallet-pane="import"',
                     b'data-wallet-pane="transfer"'):
            self.assertIn(pane, page.data)
        # The transfer pane needs the signer; the page must serve it.
        self.assertEqual(200, self._client().get('/assets/qsc_pq.js').status_code)

    def test_wallet_creation_requires_csrf_and_downloads_wallet(self):
        client = self._client()
        page = client.get('/')
        token = re.search(rb'name="csrf" value="([^"]+)"', page.data).group(1).decode()
        forbidden = client.post('/wallet/create', data={
            'csrf': 'wrong', 'scheme': 'ml_dsa_44', 'passphrase': ''})
        self.assertEqual(403, forbidden.status_code)
        created = client.post('/wallet/create', data={
            'csrf': token, 'scheme': 'ml_dsa_44', 'passphrase': ''})
        self.assertEqual(200, created.status_code)
        self.assertEqual('attachment',
                         created.headers['Content-Disposition'].split(';')[0])
        wallet = created.get_json()
        self.assertEqual(1, len(wallet['addresses']))

    def test_balances_for_imported_addresses(self):
        data = self._client().post('/api/wallet/addresses',
                                   json={'addresses': [ADDRESS]}).get_json()
        self.assertEqual(ADDRESS, data['results'][0]['address'])
        self.assertEqual('1.5000 QSC', data['results'][0]['balance'])
        self.assertEqual(4, data['results'][0]['nonce'])

    def test_unknown_assets_are_not_served(self):
        self.assertEqual(404, self._client().get('/assets/../app.py').status_code)

    def test_transfer_needs_a_positive_amount(self):
        response = self._client().post('/api/transfer/prepare', json={
            'pk': '00' * 1312, 'to': ADDRESS, 'amount': 0, 'fee': 0})
        self.assertEqual(400, response.status_code)
        self.assertIn('amount must be positive', response.get_json()['error'])
