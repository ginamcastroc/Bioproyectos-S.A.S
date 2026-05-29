"""
Modelo de cálculo de biogás estimado.

Basado en:
- Potencial bioquímico de metano (BMP)
- Rendimiento específico de biogás
- Estimación de potencial energético
"""

from dataclasses import dataclass
from typing import Dict
from config import constants


@dataclass
class BiogasInput:
    """Datos de entrada para cálculo de biogás"""
    organic_waste_kg_day: float  # Residuos orgánicos (kg/día)
    sludge_volatile_solids_kg_day: float  # Sólidos volátiles lodos (kg/día)
    organic_matter_percent: float = 85.0  # Porcentaje de materia orgánica
    degradability_factor: float = 0.75  # Factor de degradabilidad


@dataclass
class BiogasOutput:
    """Datos de salida del cálculo de biogás"""
    biogas_m3_day: float
    biogas_m3_year: float
    methane_m3_day: float
    methane_m3_year: float
    co2_m3_day: float
    h2s_m3_day: float
    energy_potential_kwh_day: float
    energy_potential_kwh_year: float
    equivalent_natural_gas_m3_day: float
    co_equiv_reduced_ton_year: float


class BiogasCalculator:
    """Calculador de biogás"""
    
    def __init__(self):
        self.bmp = constants.BIOCHEMICAL_METHANE_POTENTIAL
        self.biogas_yield = constants.BIOGAS_YIELD
        self.methane_content = constants.METHANE_CONTENT / 100.0
        self.co2_content = constants.CO2_CONTENT / 100.0
        self.h2s_content = constants.H2S_CONTENT / 100.0
        self.energy_potential = constants.METHANE_ENERGY_POTENTIAL
        
    def calculate(self, input_data: BiogasInput) -> BiogasOutput:
        """
        Calcula el biogás potencial a partir de residuos orgánicos y lodos.
        
        Args:
            input_data: Datos de entrada de biogás
            
        Returns:
            BiogasOutput con resultados del cálculo
        """
        # Calcular sólidos volátiles totales
        total_vs_kg_day = self._calculate_total_vs(input_data)
        
        # Calcular biogás diario
        biogas_m3_day = self._calculate_biogas_production(total_vs_kg_day)
        
        # Calcular componentes del biogás
        methane_m3_day = self._calculate_component(biogas_m3_day, self.methane_content)
        co2_m3_day = self._calculate_component(biogas_m3_day, self.co2_content)
        h2s_m3_day = self._calculate_component(biogas_m3_day, self.h2s_content)
        
        # Calcular potencial energético
        energy_kwh_day = self._calculate_energy_potential(methane_m3_day)
        
        # Equivalente de gas natural
        eq_natural_gas_m3_day = self._calculate_natural_gas_equivalent(methane_m3_day)
        
        # Equivalente CO2 reducido
        co2_reduced_ton_year = self._calculate_co2_reduction(methane_m3_day)
        
        # Anualizados
        biogas_m3_year = biogas_m3_day * constants.DAYS_PER_YEAR
        methane_m3_year = methane_m3_day * constants.DAYS_PER_YEAR
        energy_kwh_year = energy_kwh_day * constants.DAYS_PER_YEAR
        
        return BiogasOutput(
            biogas_m3_day=biogas_m3_day,
            biogas_m3_year=biogas_m3_year,
            methane_m3_day=methane_m3_day,
            methane_m3_year=methane_m3_year,
            co2_m3_day=co2_m3_day,
            h2s_m3_day=h2s_m3_day,
            energy_potential_kwh_day=energy_kwh_day,
            energy_potential_kwh_year=energy_kwh_year,
            equivalent_natural_gas_m3_day=eq_natural_gas_m3_day,
            co_equiv_reduced_ton_year=co2_reduced_ton_year
        )
    
    def _calculate_total_vs(self, input_data: BiogasInput) -> float:
        """Calcula el total de sólidos volátiles"""
        # Sólidos volátiles de residuos orgánicos
        organic_vs = (input_data.organic_waste_kg_day * 
                     (input_data.organic_matter_percent / 100.0) * 
                     constants.ORGANIC_MATTER_TO_VS_FACTOR)
        
        # Total VS = lodos + residuos orgánicos
        total_vs = input_data.sludge_volatile_solids_kg_day + organic_vs
        
        # Aplicar factor de degradabilidad
        return total_vs * input_data.degradability_factor
    
    def _calculate_biogas_production(self, total_vs_kg: float) -> float:
        """Calcula la producción de biogás"""
        return total_vs_kg * self.biogas_yield
    
    def _calculate_component(self, biogas_m3: float, component_fraction: float) -> float:
        """Calcula la cantidad de un componente específico en el biogás"""
        return biogas_m3 * component_fraction
    
    def _calculate_energy_potential(self, methane_m3: float) -> float:
        """Calcula el potencial energético en kWh"""
        return methane_m3 * self.energy_potential
    
    def _calculate_natural_gas_equivalent(self, methane_m3: float) -> float:
        """
        Calcula equivalente de gas natural
        1 m³ de CH4 ≈ 0.9 m³ de gas natural
        """
        return methane_m3 * 0.9
    
    def _calculate_co2_reduction(self, methane_m3: float) -> float:
        """
        Calcula la reducción equivalente de CO2
        1 kg de CH4 = 25 kg CO2 equivalente (en términos de calentamiento global)
        Densidad CH4 ≈ 0.72 kg/m³
        """
        methane_kg_day = methane_m3 * 0.72
        co2_equiv_day = methane_kg_day * 25
        co2_equiv_year = co2_equiv_day * constants.DAYS_PER_YEAR
        return co2_equiv_year / 1000  # Convertir a toneladas
    
    def get_summary(self, output: BiogasOutput) -> Dict:
        """Retorna un resumen de los resultados"""
        return {
            "Production": {
                "Biogas (m³/day)": round(output.biogas_m3_day, 2),
                "Biogas (m³/year)": round(output.biogas_m3_year, 2),
                "Methane (m³/day)": round(output.methane_m3_day, 2),
                "Methane (m³/year)": round(output.methane_m3_year, 2),
            },
            "Composition": {
                "CH4 (%)": round(self.methane_content * 100, 1),
                "CO2 (%)": round(self.co2_content * 100, 1),
                "H2S (%)": round(self.h2s_content * 100, 1),
                "CO2 (m³/day)": round(output.co2_m3_day, 2),
                "H2S (m³/day)": round(output.h2s_m3_day, 3),
            },
            "Energy Potential": {
                "Daily (kWh/day)": round(output.energy_potential_kwh_day, 2),
                "Annual (kWh/year)": round(output.energy_potential_kwh_year, 2),
                "Natural Gas Equivalent (m³/day)": round(output.equivalent_natural_gas_m3_day, 2),
            },
            "Environmental Impact": {
                "CO2 Equivalent Reduced (ton/year)": round(output.co_equiv_reduced_ton_year, 2),
            }
        }
