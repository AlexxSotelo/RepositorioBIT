"""Comprueba que todos los datasets se pueden cargar y muestra su tamaño.

Uso: python bin/verificar_datos.py
"""

from proyectos_bit.datos import DATASETS, cargar_datos


def main() -> None:
    for nombre in DATASETS:
        filas, columnas = cargar_datos(nombre, low_memory=False).shape
        print(f"{nombre:<16} {filas:>7} filas  {columnas:>3} columnas")


if __name__ == "__main__":
    main()
