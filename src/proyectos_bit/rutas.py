"""Rutas del proyecto, independientes del equipo y del directorio de trabajo.

Requiere instalar el paquete en modo editable: ``pip install -e .``
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

ARCHIVO_ENV = RAIZ / ".env"
DATOS_RAW = RAIZ / "data" / "raw"
DATOS_EXTERNOS = RAIZ / "data" / "external"
FIGURAS = RAIZ / "reports" / "figures"

GEOJSON_DEPARTAMENTOS = DATOS_EXTERNOS / "departamentos_colombia.geojson"
