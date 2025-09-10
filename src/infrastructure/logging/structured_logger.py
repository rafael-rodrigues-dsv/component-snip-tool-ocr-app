"""
Sistema de logging estruturado para a aplicação OCR
"""

import logging
import sys
from datetime import datetime
from typing import Optional

class StructuredLogger:
    """Logger estruturado com formatação personalizada"""
    
    def __init__(self, name: str = "OCRApp"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        # Evitar duplicação de handlers
        if not self.logger.handlers:
            self._setup_console_handler()
    
    def _setup_console_handler(self):
        """Configura handler para console com formatação personalizada"""
        
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        
        # Formatter personalizado
        formatter = logging.Formatter(
            fmt='%(message)s',
            datefmt='%H:%M:%S'
        )
        
        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
    
    def _format_message(self, level: str, message: str) -> str:
        """Formata mensagem com timestamp e nível"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        return f"[{timestamp}] {message}"
    
    def info(self, message: str):
        """Log de informação"""
        formatted_msg = self._format_message("INFO", message)
        self.logger.info(formatted_msg)
    
    def error(self, message: str):
        """Log de erro"""
        formatted_msg = self._format_message("ERRO", message)
        self.logger.error(formatted_msg)
    
    def warning(self, message: str):
        """Log de aviso"""
        formatted_msg = self._format_message("WARN", message)
        self.logger.warning(formatted_msg)
    
    def debug(self, message: str):
        """Log de debug"""
        formatted_msg = self._format_message("DEBUG", message)
        self.logger.debug(formatted_msg)
    
    def success(self, message: str):
        """Log de sucesso (usando info com formatação especial)"""
        self.info(message)