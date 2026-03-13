import requests

class ExchangeConnector:
    def __init__(self, exchange_name, api_key, api_secret):
        self.exchange_name = exchange_name
        self.api_key = api_key
        self.api_secret = api_secret

    def get_market_data(self):
        if self.exchange_name == 'Binance':
            return self._get_binance_market_data()
        elif self.exchange_name == 'Coinbase':
            return self._get_coinbase_market_data()
        # Add more exchanges as needed
        else:
            raise ValueError('Unsupported exchange')

    def _get_binance_market_data(self):
        url = 'https://api.binance.com/api/v3/ticker/price'
        response = requests.get(url)
        return response.json()

    def _get_coinbase_market_data(self):
        url = 'https://api.coinbase.com/v2/prices/spot?currency=USD'
        response = requests.get(url)
        return response.json()