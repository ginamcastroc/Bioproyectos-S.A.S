# PTAR Subproductos Valorización - Prototipo Piloto

Sistema de valorización de subproductos de plantas de tratamiento de aguas residuales (PTAR), transformando lodos, residuos orgánicos y aguas tratadas en productos de valor ambiental.

## 📋 Descripción del Proyecto

Este prototipo piloto implementa modelos matemáticos para:
- **Biosólidos**: Estimación de biosólidos para mejoramiento de suelos
- **Biogás**: Cálculo de potencial de biogás generado
- **Agua Reutilizable**: Balance hídrico para riego
- **Indicadores Ambientales**: Parámetros de calidad (DQO, DBO, N, P, etc.)

## 🎯 Entrada de Datos

- Lodos de PTAR (kg/día, humedad, contenido de materia seca)
- Residuos orgánicos (kg/día, composición)
- Aguas residuales tratadas (m³/día, parámetros de calidad)

## ✅ Salidas Valorizadas

- Biosólidos para mejoramiento de suelos (kg/día, calidad)
- Biogás estimado (m³/día, potencial energético)
- Agua reutilizable para riego (m³/día, aptitud)
- Indicadores ambientales (parámetros de calidad)

## 🏗️ Estructura del Proyecto

```
Bioproyectos-S.A.S/
├── README.md
├── requirements.txt
├── config/
│   ├── __init__.py
│   └── constants.py              # Constantes y parámetros globales
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── biosolids.py          # Modelo de biosólidos
│   │   ├── biogas.py             # Modelo de biogás
│   │   ├── water_reuse.py        # Modelo de agua reutilizable
│   │   └── environmental_indicators.py  # Indicadores ambientales
│   └── utils/
│       ├── __init__.py
│       └── validators.py         # Validación de datos
├── tests/
│   ├── __init__.py
│   ├── test_biosolids.py
│   └── test_biogas.py
└── docs/
    └── methodology.md            # Metodología de cálculos
```

## 🚀 Instalación

```bash
# Clonar repositorio
git clone https://github.com/ginamcastroc/Bioproyectos-S.A.S.git
cd Bioproyectos-S.A.S

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

## 🧪 Tests

```bash
# Ejecutar todos los tests
pytest

# Tests con cobertura
pytest --cov=src
```

## 📝 Licencia

Bioproyectos S.A.S - 2026

## 👥 Contribuidores

- Gina María Castro
