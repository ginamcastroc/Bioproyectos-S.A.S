# Metodología de Cálculos - PTAR Subproductos Valorización

## 1. BIOSÓLIDOS

### 1.1 Concepto
Los biosólidos son lodos de depuradora tratados que pueden ser utilizados de forma segura en aplicaciones agrícolas.

### 1.2 Cálculos

#### Materia Seca
```
MS (kg/día) = Masa_lodos × (% materia seca / 100)
```

#### Sólidos Volátiles
```
SV (kg/día) = MS × (% materia orgánica / 100) × 0.85
```

#### Biosólidos
```
Biosólidos (kg/día) = MS × 0.85
```

#### Nutrientes
```
N (kg/día) = Biosólidos × 0.04  (4% N)
P (kg/día) = Biosólidos × 0.02  (2% P)
K (kg/día) = Biosólidos × 0.01  (1% K)
```

## 2. BIOGÁS

### 2.1 Concepto
El biogás es una mezcla de gases generada durante la descomposición anaeróbica de materia orgánica.

### 2.2 Cálculos

#### Producción de Biogás
```
Biogás (m³/día) = SV_total × 0.30 m³/kg SV
```

#### Componentes
```
CH₄ (m³/día) = Biogás × 0.60
CO₂ (m³/día) = Biogás × 0.35
H₂S (m³/día) = Biogás × 0.02
```

#### Potencial Energético
```
Energía (kWh/día) = CH₄ (m³/día) × 9.97 kWh/m³
```

## 3. AGUA REUTILIZABLE PARA RIEGO

### 3.1 Parámetros de Evaluación

| Parámetro | Unidad | Límite sin Restricciones |
|---|---|---|
| DQO | mg/L | 100 |
| SST | mg/L | 50 |
| DBO | mg/L | 30 |

## 4. INDICADORES AMBIENTALES

### 4.1 Eficiencia de Remoción
```
Eficiencia (%) = ((Conc_influente - Conc_efluente) / Conc_influente) × 100
```

### 4.2 Carga Removida
```
Carga_removida (kg/día) = (Conc_inf - Conc_eff) × Flujo × 1000 / 1,000,000
```
