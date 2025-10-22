from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QFormLayout
from PyQt5.QtCore import Qt
import logging

class CurrencyInputs(QWidget):
    def __init__(self, signals):
        super().__init__()
        self.signals = signals
        self.active_field = None
        self.updating = False
        self.logger = logging.getLogger(__name__)
        self.init_ui()
        self.setup_connections()
        self.logger.debug("CurrencyInputs initialized")
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        form_layout = QFormLayout()
        
        self.usd_input = QLineEdit()
        self.eur_input = QLineEdit()
        self.rub_input = QLineEdit()
        
        self.usd_input.setObjectName("usd_input")
        self.eur_input.setObjectName("eur_input")
        self.rub_input.setObjectName("rub_input")
        
        for input_field in [self.usd_input, self.eur_input, self.rub_input]:
            input_field.setAlignment(Qt.AlignRight)
        
        form_layout.addRow("Доллары (USD):", self.usd_input)
        form_layout.addRow("Евро (EUR):", self.eur_input)
        form_layout.addRow("Рубли (RUB):", self.rub_input)
        
        layout.addLayout(form_layout)
        self.setLayout(layout)
    
    def setup_connections(self):
        self.logger.debug("Setting up input connections")
        
        # Подключаем только пользовательский ввод
        self.usd_input.textChanged.connect(self.on_usd_changed)
        self.eur_input.textChanged.connect(self.on_eur_changed)
        self.rub_input.textChanged.connect(self.on_rub_changed)
        
        self.signals.clear_all.connect(self.clear_all_fields)
        
        # НЕ подключаем сигналы обновления полей - это создает рекурсию!
        # Вместо этого конвертер будет напрямую обновлять поля
        
        self.logger.debug("Input connections setup completed")
    
    def on_usd_changed(self, text):
        if self.updating:
            return
            
        if self.usd_input.hasFocus():
            self.logger.debug(f"USD input changed: '{text}'")
            self.active_field = 'USD'
            if text and self.is_float(text):
                try:
                    value = float(text)
                    self.logger.debug(f"Emitting usd_changed signal: {value}")
                    self.signals.usd_changed.emit(value)
                except ValueError:
                    self.logger.warning(f"Failed to convert '{text}' to float")
            elif not text:
                self.logger.debug("USD input cleared, clearing other fields")
                self.clear_other_fields('USD')
    
    def on_eur_changed(self, text):
        if self.updating:
            return
            
        if self.eur_input.hasFocus():
            self.logger.debug(f"EUR input changed: '{text}'")
            self.active_field = 'EUR'
            if text and self.is_float(text):
                try:
                    value = float(text)
                    self.logger.debug(f"Emitting eur_changed signal: {value}")
                    self.signals.eur_changed.emit(value)
                except ValueError:
                    self.logger.warning(f"Failed to convert '{text}' to float")
            elif not text:
                self.logger.debug("EUR input cleared, clearing other fields")
                self.clear_other_fields('EUR')
    
    def on_rub_changed(self, text):
        if self.updating:
            return
            
        if self.rub_input.hasFocus():
            self.logger.debug(f"RUB input changed: '{text}'")
            self.active_field = 'RUB'
            if text and self.is_float(text):
                try:
                    value = float(text)
                    self.logger.debug(f"Emitting rub_changed signal: {value}")
                    self.signals.rub_changed.emit(value)
                except ValueError:
                    self.logger.warning(f"Failed to convert '{text}' to float")
            elif not text:
                self.logger.debug("RUB input cleared, clearing other fields")
                self.clear_other_fields('RUB')
    
    def update_usd_field(self, value):
        """Прямое обновление поля USD (вызывается из конвертера)"""
        if self.updating:
            return
            
        # Используем простое логирование чтобы избежать рекурсии в форматировании
        self.logger.debug("Updating USD field")
        self.updating = True
        try:
            self.usd_input.setText(f"{value:.4f}")
        except Exception as e:
            self.logger.error("Error updating USD field: %s", str(e))
        finally:
            self.updating = False
    
    def update_eur_field(self, value):
        """Прямое обновление поля EUR (вызывается из конвертера)"""
        if self.updating:
            return
            
        self.logger.debug("Updating EUR field")
        self.updating = True
        try:
            self.eur_input.setText(f"{value:.4f}")
        except Exception as e:
            self.logger.error("Error updating EUR field: %s", str(e))
        finally:
            self.updating = False
    
    def update_rub_field(self, value):
        """Прямое обновление поля RUB (вызывается из конвертера)"""
        if self.updating:
            return
            
        self.logger.debug("Updating RUB field")
        self.updating = True
        try:
            self.rub_input.setText(f"{value:.2f}")
        except Exception as e:
            self.logger.error("Error updating RUB field: %s", str(e))
        finally:
            self.updating = False
    
    def clear_other_fields(self, source_currency):
        self.logger.debug("Clearing other fields")
        self.updating = True
        try:
            if source_currency == 'USD':
                self.eur_input.clear()
                self.rub_input.clear()
            elif source_currency == 'EUR':
                self.usd_input.clear()
                self.rub_input.clear()
            elif source_currency == 'RUB':
                self.usd_input.clear()
                self.eur_input.clear()
        except Exception as e:
            self.logger.error("Error clearing fields: %s", str(e))
        finally:
            self.updating = False
    
    def clear_all_fields(self):
        self.logger.debug("Clearing all fields")
        self.updating = True
        try:
            self.usd_input.clear()
            self.eur_input.clear()
            self.rub_input.clear()
        except Exception as e:
            self.logger.error("Error clearing all fields: %s", str(e))
        finally:
            self.updating = False
    
    def is_float(self, value):
        try:
            float(value)
            return True
        except ValueError:
            return False