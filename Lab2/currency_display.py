from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt

class CurrencyDisplay(QWidget):
    def __init__(self, signals):
        super().__init__()
        self.signals = signals
        self.init_ui()
        self.setup_connections()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Метка для отображения текущих курсов
        self.rates_label = QLabel("Загрузка курсов...")
        self.rates_label.setAlignment(Qt.AlignCenter)
        self.rates_label.setStyleSheet("color: blue; font-weight: bold;")
        
        # Метка статуса
        self.status_label = QLabel("")
        self.status_label.setAlignment(Qt.AlignCenter)
        
        # Кнопка обновления курсов
        self.update_button = QPushButton("Обновить курсы")
        
        # Кнопка очистки
        self.clear_button = QPushButton("Очистить все поля")
        
        layout.addWidget(self.rates_label)
        layout.addWidget(self.status_label)
        layout.addWidget(self.update_button)
        layout.addWidget(self.clear_button)
        
        self.setLayout(layout)
    
    def setup_connections(self):
        """Настраиваем соединения"""
        self.clear_button.clicked.connect(self.signals.clear_all.emit)
    
    def update_rates_display(self, rates):
        """Обновляет отображение курсов валют"""
        rates_text = (f"Текущие курсы:\n\n" 
                      f"1 USD = {rates['USD']['EUR']:.4f} EUR\n\n"
                      f"1 USD = {rates['USD']['RUB']:.2f} RUB\n\n"
                      f"1 EUR = {rates['EUR']['RUB']:.2f} RUB")
        self.rates_label.setText(rates_text)
    
    def show_error(self, message):
        """Показывает сообщение об ошибке"""
        self.status_label.setText(message)
        self.status_label.setStyleSheet("color: red;")
    
    def clear_status(self):
        """Очищает статусное сообщение"""
        self.status_label.setText("")
        self.status_label.setStyleSheet("")