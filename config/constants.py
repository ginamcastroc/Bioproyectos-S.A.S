"""
Constantes y parámetros globales para cálculos de valorización
"""

# ============================================================================
# PARÁMETROS DE BIOSÓLIDOS
# ============================================================================

# Humedad típica en lodos de PTAR (%)
TYPICAL_SLUDGE_HUMIDITY = 80.0

# Contenido de materia seca en lodos (%)
DRY_MATTER_CONTENT = 20.0

# Factor de conversión de lodos a biosólidos
SLUDGE_TO_BIOSOLIDS_FACTOR = 0.85

# Densidad de biosólidos (kg/m³)
BIOSOLIDS_DENSITY = 1200

# Contenido de nutrientes típico en biosólidos
BIOSOLIDS_N_CONTENT = 0.04  # 4% N
BIOSOLIDS_P_CONTENT = 0.02  # 2% P
BIOSOLIDS_K_CONTENT = 0.01  # 1% K

# Humedad máxima permitida para biosólidos (%)
MAX_BIOSOLIDS_HUMIDITY = 30.0

# ============================================================================
# PARÁMETROS DE BIOGÁS
# ============================================================================

# Potencial bioquímico de metano (m³ CH4/kg SV)
BIOCHEMICAL_METHANE_POTENTIAL = 0.25

# Factor de conversión de materia orgánica a sólidos volátiles
ORGANIC_MATTER_TO_VS_FACTOR = 0.85

# Rendimiento específico de biogás (m³/kg SV)
BIOGAS_YIELD = 0.30

# Contenido de metano en biogás (%)
METHANE_CONTENT = 60.0

# Contenido de CO2 en biogás (%)
CO2_CONTENT = 35.0

# Contenido de H2S en biogás (%)
H2S_CONTENT = 2.0

# Potencial energético del metano (kWh/m³)
METHANE_ENERGY_POTENTIAL = 9.97

# ============================================================================
# PARÁMETROS DE AGUA REUTILIZABLE
# ============================================================================

# DQO máxima para agua de riego (mg/L)
MAX_DQO_IRRIGATION = 100.0

# DBO máxima para agua de riego (mg/L)
MAX_DBO_IRRIGATION = 30.0

# SST máximo para agua de riego (mg/L)
MAX_SST_IRRIGATION = 50.0

# Nitrógeno total máximo (mg/L)
MAX_N_IRRIGATION = 30.0

# Fósforo total máximo (mg/L)
MAX_P_IRRIGATION = 5.0

# Coliformes fecales máximos (UFC/100mL)
MAX_FECAL_COLIFORMS = 1000

# Densidad del agua (kg/m³)
WATER_DENSITY = 1000

# ============================================================================
# FACTORES DE CONVERSIÓN Y CONSTANTES GENERALES
# ============================================================================

# Factor de conversión kg a toneladas
KG_TO_TON = 0.001

# Factor de conversión m³ a L
M3_TO_L = 1000

# Días en un año
DAYS_PER_YEAR = 365

# Horas en un día
HOURS_PER_DAY = 24
