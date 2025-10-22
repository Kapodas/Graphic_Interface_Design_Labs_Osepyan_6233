import sys
from PyQt5.QtWidgets import QApplication
from currency_converter_app import CurrencyConverterApp  
import logging
from PyQt5.QtCore import pyqtRemoveInputHook

# Настройка логирования
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('converter_debug.log'),
        logging.StreamHandler(sys.stdout)
    ]
)

# Для отладки в PyQt
pyqtRemoveInputHook()


def main():
    app = QApplication(sys.argv)
    
    converter = CurrencyConverterApp()  
    converter.show()
    
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()