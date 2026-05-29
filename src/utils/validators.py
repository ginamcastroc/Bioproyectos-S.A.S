"""
Validadores para datos de entrada
"""

from typing import Tuple


class InputValidator:
    """Validador de datos de entrada"""
    
    @staticmethod
    def validate_positive_float(value: float, field_name: str) -> Tuple[bool, str]:
        """Valida que un valor sea positivo"""
        if value <= 0:
            return False, f"{field_name} debe ser mayor a 0"
        return True, ""
    
    @staticmethod
    def validate_percentage(value: float, field_name: str) -> Tuple[bool, str]:
        """Valida que un valor esté entre 0 y 100"""
        if value < 0 or value > 100:
            return False, f"{field_name} debe estar entre 0 y 100"
        return True, ""
