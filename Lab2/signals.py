from PyQt5.QtCore import QObject, pyqtSignal

class CurrencySignals(QObject):
    usd_changed = pyqtSignal(float)
    eur_changed = pyqtSignal(float)
    rub_changed = pyqtSignal(float)
    clear_all = pyqtSignal()
    rates_updated = pyqtSignal(dict)