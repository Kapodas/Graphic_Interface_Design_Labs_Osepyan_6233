import requests
from bs4 import BeautifulSoup
from PyQt5.QtCore import QObject, pyqtSignal

class ExchangeRateService(QObject):
    rates_updated = pyqtSignal(dict)
    error_occurred = pyqtSignal(str)
    
    def __init__(self):
        super().__init__()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.exchange_rates = {}
    
    def fetch_rates(self):
        """Получает актуальные курсы валют с Google"""
        try:
            # Курс USD/RUB
            usd_rub = self._get_rate('https://www.google.com/search?q=доллар+к+рублю', 2, 75.0)
            
            # Курс EUR/RUB
            eur_rub = self._get_rate('https://www.google.com/search?q=евро+к+рублю', 2, 88.0)
            
            # Курс EUR/USD
            eur_usd = self._get_rate('https://www.google.com/search?q=евро+к+доллару', 4, 0.85)
            
            # Обновляем курсы
            self.exchange_rates = {
                'USD': {'EUR': 1/eur_usd if eur_usd else 0.85, 'RUB': usd_rub},
                'EUR': {'USD': eur_usd, 'RUB': eur_rub},
                'RUB': {'USD': 1/usd_rub if usd_rub else 0.013, 'EUR': 1/eur_rub if eur_rub else 0.011}
            }
            
            self.rates_updated.emit(self.exchange_rates)
            return True
            
        except Exception as e:
            error_msg = f"Ошибка получения курсов: {e}"
            self.error_occurred.emit(error_msg)
            return False
    
    def _get_rate(self, url, precision, default):
        """Вспомогательный метод для получения курса"""
        try:
            full_page = requests.get(url, headers=self.headers, timeout=5)
            soup = BeautifulSoup(full_page.content, 'html.parser')
            element = soup.find("span", {"class": "DFlfde", "class": "SwHCTb", "data-precision": precision})
            return float(element.text.replace(",", ".")) if element else default
        except:
            return default