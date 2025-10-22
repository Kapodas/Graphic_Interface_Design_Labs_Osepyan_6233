from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout
from PyQt5.QtCore import QTimer
import logging
from signals import CurrencySignals
from exchange_rates import ExchangeRateService
from currency_inputs import CurrencyInputs
from currency_converter import CurrencyConverter
from currency_display import CurrencyDisplay

class CurrencyConverterApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.logger = logging.getLogger(__name__)
        self.logger.debug("Initializing CurrencyConverterApp")
        
        self.signals = CurrencySignals()
        self.exchange_service = ExchangeRateService()
        self.currency_inputs = CurrencyInputs(self.signals)
        
        # Передаем inputs_widget в конвертер
        self.currency_converter = CurrencyConverter(self.signals, self.currency_inputs)
        
        self.currency_display = CurrencyDisplay(self.signals)
        
        self.init_ui()
        self.setup_connections()
        
        # Запускаем обновление курсов с небольшой задержкой
        QTimer.singleShot(100, self.update_exchange_rates)
        self.logger.debug("CurrencyConverterApp initialized successfully")
    
    def init_ui(self):
        self.setWindowTitle("Конвертер валют (онлайн курсы)")
        self.setFixedSize(350, 400)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        layout = QVBoxLayout()
        layout.addWidget(self.currency_inputs)
        layout.addWidget(self.currency_display)
        
        central_widget.setLayout(layout)
    
    def setup_connections(self):
        """Настраиваем все соединения между компонентами"""
        self.logger.debug("Setting up connections")
        
        # Соединяем сервис курсов с отображением
        self.exchange_service.rates_updated.connect(self.currency_display.update_rates_display)
        self.exchange_service.rates_updated.connect(self.currency_converter.update_rates)
        self.exchange_service.error_occurred.connect(self.currency_display.show_error)
        
        # Соединяем кнопку обновления с сервисом
        self.currency_display.update_button.clicked.connect(self.update_exchange_rates)
        
        # Соединяем кнопку очистки
        self.currency_display.clear_button.clicked.connect(self.signals.clear_all.emit)
        
        self.logger.debug("Connections setup completed")
    
    def update_exchange_rates(self):
        """Обновляет курсы валют"""
        self.logger.debug("Updating exchange rates")
        self.exchange_service.fetch_rates()