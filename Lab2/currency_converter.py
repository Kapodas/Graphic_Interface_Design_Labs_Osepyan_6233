from PyQt5.QtCore import QObject
import logging

class CurrencyConverter(QObject):
    def __init__(self, signals, inputs_widget):
        super().__init__()
        self.signals = signals
        self.inputs_widget = inputs_widget  # Добавляем ссылку на виджет ввода
        self.exchange_rates = {}
        self.logger = logging.getLogger(__name__)
        self.setup_connections()
        self.logger.debug("CurrencyConverter initialized")
    
    def setup_connections(self):
        self.logger.debug("Setting up converter connections")
        
        # Подключаем только сигналы от пользовательского ввода
        self.signals.usd_changed.connect(self.convert_from_usd)
        self.signals.eur_changed.connect(self.convert_from_eur)
        self.signals.rub_changed.connect(self.convert_from_rub)
        self.signals.rates_updated.connect(self.update_rates)
        
        self.logger.debug("Converter connections setup completed")
    
    def update_rates(self, rates):
        self.exchange_rates = rates
        self.logger.debug("Exchange rates updated in converter")
    
    def convert_from_usd(self, amount):
        if not self.exchange_rates:
            self.logger.warning("No exchange rates available for USD conversion")
            return
        
        self.logger.debug("Converting from USD: %s", amount)
        
        try:
            eur = amount * self.exchange_rates['USD']['EUR']
            rub = amount * self.exchange_rates['USD']['RUB']
            
            self.logger.debug("USD -> EUR: %.4f, USD -> RUB: %.2f", eur, rub)
            
            # Прямое обновление полей вместо отправки сигналов
            self.inputs_widget.update_eur_field(eur)
            self.inputs_widget.update_rub_field(rub)
            
        except Exception as e:
            self.logger.error("Error in USD conversion: %s", str(e))
    
    def convert_from_eur(self, amount):
        if not self.exchange_rates:
            self.logger.warning("No exchange rates available for EUR conversion")
            return
        
        self.logger.debug("Converting from EUR: %s", amount)
        
        try:
            usd = amount * self.exchange_rates['EUR']['USD']
            rub = amount * self.exchange_rates['EUR']['RUB']
            
            self.logger.debug("EUR -> USD: %.4f, EUR -> RUB: %.2f", usd, rub)
            
            # Прямое обновление полей вместо отправки сигналов
            self.inputs_widget.update_usd_field(usd)
            self.inputs_widget.update_rub_field(rub)
            
        except Exception as e:
            self.logger.error("Error in EUR conversion: %s", str(e))
    
    def convert_from_rub(self, amount):
        if not self.exchange_rates:
            self.logger.warning("No exchange rates available for RUB conversion")
            return
        
        self.logger.debug("Converting from RUB: %s", amount)
        
        try:
            usd = amount * self.exchange_rates['RUB']['USD']
            eur = amount * self.exchange_rates['RUB']['EUR']
            
            self.logger.debug("RUB -> USD: %.4f, RUB -> EUR: %.4f", usd, eur)
            
            # Прямое обновление полей вместо отправки сигналов
            self.inputs_widget.update_usd_field(usd)
            self.inputs_widget.update_eur_field(eur)
            
        except Exception as e:
            self.logger.error("Error in RUB conversion: %s", str(e))