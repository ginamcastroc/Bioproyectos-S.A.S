"""
Tests para módulo de biosólidos
"""

import pytest
from src.models.biosolids import BiosolidsCalculator, BiosolidsInput


class TestBiosolidsCalculator:
    """Tests del calculador de biosólidos"""
    
    def setup_method(self):
        """Setup para cada test"""
        self.calculator = BiosolidsCalculator()
    
    def test_calculate_with_valid_input(self):
        """Test cálculo con datos válidos"""
        input_data = BiosolidsInput(
            sludge_mass_kg_day=1000,
            sludge_humidity_percent=80.0,
            organic_matter_percent=85.0
        )
        
        output = self.calculator.calculate(input_data)
        
        assert output.biosolids_mass_kg_day > 0
        assert output.dry_matter_kg_day > 0
        assert output.volatile_solids_kg_day > 0
        assert output.nitrogen_content_kg_day > 0
