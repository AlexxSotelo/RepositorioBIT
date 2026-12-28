"""Carga de los conjuntos de datos del proyecto."""

import pandas as pd

from proyectos_bit.rutas import DATOS_RAW

DATASETS = {
    "salud_mental": "salud_mental_20240728.csv",
    "suelos": "analisis_suelos_colombia_20240728.csv",
    "master_class": "usuarios_master_class_ema_20240728.csv",
    "capacidad_salud": "capacidad_instalada_salud_20240805.csv",
    "estudiantes": "students_performance.csv",
}


def cargar_datos(nombre: str, **opciones) -> pd.DataFrame:
    """Carga un dataset por su nombre corto (ver ``DATASETS``).

    ``opciones`` se pasa tal cual a ``pandas.read_csv``.
    """
    if nombre not in DATASETS:
        raise ValueError(
            f"Dataset desconocido: {nombre!r}. Disponibles: {', '.join(DATASETS)}"
        )
    return pd.read_csv(DATOS_RAW / DATASETS[nombre], encoding="utf-8", **opciones)
