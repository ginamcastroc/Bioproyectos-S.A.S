"""
Modelo de cálculo de biosólidos para mejoramiento de suelos.

Basado en balance de sólidos en PTAR con consideración de:
- Humedad y contenido de materia seca
- Criterios de aptitud para uso agrícola
- Nutrientes disponibles (N, P, K)
"""

import numpy as np
from dataclasses import dataclass
from typing import Dict, Tuple
from config import constants


@dataclass
class BiosolidsInput:
    """Datos de entrada para cálculo de biosólidos"""
    sludge_mass_kg_day: float  # Masa de lodos (kg/día)
    sludge_humidity_percent: float  # Humedad del lodo (%)
    organic_matter_percent: float  # Materia orgánica (%)
    dry_matter_percent: float = None  # Materia seca (%)
    
    def __post_init__(self):
        if self.dry_matter_percent is None:
            self.dry_matter_percent = 100 - self.sludge_humidity_percent


@dataclass
class BiosolidsOutput:
    """Datos de salida del cálculo de biosólidos"""
    biosolids_mass_kg_day: float
    biosolids_mass_ton_year: float
    dry_matter_kg_day: float
    volatile_solids_kg_day: float
    nitrogen_content_kg_day: float
    phosphorus_content_kg_day: float
    potassium_content_kg_day: float
    humidity_percent: float
    quality_rating: str  # excellent, good, acceptable, poor
    agricultural_suitability: bool


class BiosolidsCalculator:
    """Calculador de biosólidos"""
    
    def __init__(self):
        self.min_acceptable_dry_matter = 20.0  # % mínima de materia seca
        self.max_acceptable_humidity = constants.MAX_BIOSOLIDS_HUMIDITY
        
    def calculate(self, input_data: BiosolidsInput) -> BiosolidsOutput:
        """
        Calcula los biosólidos a partir de lodos de PTAR.
        
        Args:
            input_data: Datos de entrada de biosólidos
            
        Returns:
            BiosolidsOutput con resultados del cálculo
        """
        # Calcular masa de materia seca
        dry_matter_kg_day = self._calculate_dry_matter(input_data)
        
        # Calcular sólidos volátiles
        volatile_solids_kg_day = self._calculate_volatile_solids(
            dry_matter_kg_day,
            input_data.organic_matter_percent
        )
        
        # Calcular biosólidos (considerando factor de conversión)
        biosolids_mass_kg_day = self._calculate_biosolids_mass(dry_matter_kg_day)
        
        # Calcular contenido de nutrientes
        nitrogen_kg_day = self._calculate_nutrient_content(
            biosolids_mass_kg_day,
            constants.BIOSOLIDS_N_CONTENT
        )
        phosphorus_kg_day = self._calculate_nutrient_content(
            biosolids_mass_kg_day,
            constants.BIOSOLIDS_P_CONTENT
        )
        potassium_kg_day = self._calculate_nutrient_content(
            biosolids_mass_kg_day,
            constants.BIOSOLIDS_K_CONTENT
        )
        
        # Calcular humedad del biosólido
        biosolids_humidity = self._calculate_biosolids_humidity(
            biosolids_mass_kg_day,
            dry_matter_kg_day
        )
        
        # Evaluar calidad y aptitud agrícola
        quality_rating = self._assess_quality(biosolids_humidity, dry_matter_kg_day)
        agricultural_suitability = self._assess_agricultural_suitability(
            biosolids_humidity,
            dry_matter_kg_day
        )
        
        # Calcular anualizado
        biosolids_ton_year = biosolids_mass_kg_day * constants.KG_TO_TON * constants.DAYS_PER_YEAR
        
        return BiosolidsOutput(
            biosolids_mass_kg_day=biosolids_mass_kg_day,
            biosolids_mass_ton_year=biosolids_ton_year,
            dry_matter_kg_day=dry_matter_kg_day,
            volatile_solids_kg_day=volatile_solids_kg_day,
            nitrogen_content_kg_day=nitrogen_kg_day,
            phosphorus_content_kg_day=phosphorus_kg_day,
            potassium_content_kg_day=potassium_kg_day,
            humidity_percent=biosolids_humidity,
            quality_rating=quality_rating,
            agricultural_suitability=agricultural_suitability
        )
    
    def _calculate_dry_matter(self, input_data: BiosolidsInput) -> float:
        """Calcula la masa de materia seca"""
        return input_data.sludge_mass_kg_day * (input_data.dry_matter_percent / 100.0)
    
    def _calculate_volatile_solids(self, dry_matter_kg: float, organic_matter_percent: float) -> float:
        """Calcula los sólidos volátiles (materia orgánica)"""
        return dry_matter_kg * (organic_matter_percent / 100.0)
    
    def _calculate_biosolids_mass(self, dry_matter_kg: float) -> float:
        """Calcula la masa de biosólidos aplicando factor de conversión"""
        return dry_matter_kg * constants.SLUDGE_TO_BIOSOLIDS_FACTOR
    
    def _calculate_nutrient_content(self, biosolids_kg: float, nutrient_fraction: float) -> float:
        """Calcula el contenido de nutrientes específicos"""
        return biosolids_kg * nutrient_fraction
    
    def _calculate_biosolids_humidity(self, biosolids_kg: float, dry_matter_kg: float) -> float:
        """Calcula la humedad final del biosólido"""
        if dry_matter_kg == 0:
            return 100.0
        total_mass = biosolids_kg + (biosolids_kg - dry_matter_kg)
        if total_mass == 0:
            return 0.0
        return ((total_mass - dry_matter_kg) / total_mass) * 100.0
    
    def _assess_quality(self, humidity: float, dry_matter_kg: float) -> str:
        """Evalúa la calidad del biosólido basado en humedad"""
        if humidity <= 15.0 and dry_matter_kg > 0:
            return "excellent"
        elif humidity <= 20.0:
            return "good"
        elif humidity <= self.max_acceptable_humidity:
            return "acceptable"
        else:
            return "poor"
    
    def _assess_agricultural_suitability(self, humidity: float, dry_matter_kg: float) -> bool:
        """Evalúa la aptitud para uso agrícola"""
        conditions = [
            humidity <= self.max_acceptable_humidity,
            dry_matter_kg >= self.min_acceptable_dry_matter,
            dry_matter_kg > 0
        ]
        return all(conditions)
    
    def get_summary(self, output: BiosolidsOutput) -> Dict:
        """Retorna un resumen de los resultados"""
        return {
            "Production": {
                "Daily (kg)": round(output.biosolids_mass_kg_day, 2),
                "Annual (ton)": round(output.biosolids_mass_ton_year, 2),
            },
            "Composition": {
                "Dry Matter (kg/day)": round(output.dry_matter_kg_day, 2),
                "Volatile Solids (kg/day)": round(output.volatile_solids_kg_day, 2),
                "Humidity (%)": round(output.humidity_percent, 2),
            },
            "Nutrients": {
                "Nitrogen (kg/day)": round(output.nitrogen_content_kg_day, 3),
                "Phosphorus (kg/day)": round(output.phosphorus_content_kg_day, 3),
                "Potassium (kg/day)": round(output.potassium_content_kg_day, 3),
            },
            "Quality": {
                "Rating": output.quality_rating,
                "Agricultural Suitability": output.agricultural_suitability,
            }
        }
