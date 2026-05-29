"""
Tests para módulo de biogás
"""

import pytest
from src.models.biogas import BiogasCalculator, BiogasInput


class TestBiogasCalculator:
    """Tests del calculador de biogás"""
    
    def setup_method(self):
        """Setup para cada test"""
        self.calculator = BiogasCalculator()
    
    def test_calculate_with_valid_input(self):
        """Test cálculo con datos válidos"""
        input_data = BiogasInput(
            organic_waste_kg_day=500,
            sludge_volatile_solids_kg_day=100
        )
        
        output = self.calculator.calculate(input_data)
        
        assert output.biogas_m3_day > 0
        assert output.biogas_m3_year > 0
        assert output.methane_m3_day > 0
