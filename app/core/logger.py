import logging
import sys
from typing import Any, Dict

class StructuredLogger:
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        if not self.logger.handlers:
            handler = logging.StreamHandler(sys.stdout)
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)
    
    def info(self, message: str, extra: Dict[str, Any] = None):
        self.logger.info(message, extra=extra or {})
    
    def error(self, message: str, extra: Dict[str, Any] = None):
        self.logger.error(message, extra=extra or {})
    
    def warning(self, message: str, extra: Dict[str, Any] = None):
        self.logger.warning(message, extra=extra or {})

logger = StructuredLogger("hrms-chatbot")