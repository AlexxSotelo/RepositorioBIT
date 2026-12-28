<div align="center">

![ProyectoBIT2](https://github.com/user-attachments/assets/21feaa04-f09c-4745-bfc1-3e2cf735137c)

# Proyectos del Bootcamp BIT

Análisis de datos con Python: visualización, mapas, SQL, APIs, limpieza de datos y Machine Learning.

[Salud en Colombia](#salud-en-colombia) · [Proyecto final](#proyecto-final-rendimiento-de-estudiantes) · [Notebooks](#notebooks) · [Instalación](#instalación)

</div>

## Sobre este proyecto

Este proyecto es una recopilación de los trabajos y ejercicios que he realizado durante mi participación en el bootcamp de Data Analysis de BIT. A través de este repositorio busco documentar mi progreso y compartir mi aprendizaje en el campo del análisis de datos.

**Objetivos**

- **Aprender y dominar librerías clave:** mejorar mi uso de Matplotlib, pandas, Seaborn y NumPy, entre otras, para la visualización y el análisis de datos.
- **Fortalecer mis habilidades de análisis:** aplicar diferentes técnicas, incluyendo análisis numérico y geográfico.
- **Aplicar el conocimiento del bootcamp:** poner en práctica lo aprendido para consolidar mi formación y preparación profesional.

## Salud en Colombia

¿Cómo se reparten las camas, las salas y las ambulancias entre los departamentos? Uso [datos abiertos](https://www.datos.gov.co/Salud-y-Protecci-n-Social/Cantidad-de-ambulancias-camas-y-salas-consideradas/fa2g-cdft/about_data) de 2020, el último año completo del dataset.

<div align="center">
  <img src="reports/figures/03_04_analisis_geografico/mapa_departamentos.png" width="480" alt="Mapa de Colombia con la cantidad de salas y camas por departamento en 2020">
  <br>
  <sub>Quirófanos, salas de parto y camas de cuidado intensivo y mental. San Andrés y Providencia queda fuera del encuadre.</sub>
</div>

<br>

- Bogotá, Valle del Cauca y Antioquia reúnen cerca de un tercio de las ambulancias y el 40 % de las camas de cuidados intensivos.
- Amazonas, Guainía, Guaviare, Vaupés y Vichada no registran ninguna cama de cuidados intensivos ni de cuidado mental.
- El 65 % de las camas son de instituciones privadas.

| Camas de cuidado intensivo | Ambulancias |
| :---: | :---: |
| ![Camas de cuidado intensivo por departamento](reports/figures/03_04_analisis_geografico/UCI_departamento.png) | ![Ambulancias por departamento](reports/figures/03_04_analisis_geografico/ambulancia_departamento.png) |
| **Camas de cuidado mental** | **Camas por naturaleza jurídica** |
| ![Camas de cuidado mental por departamento](reports/figures/03_04_analisis_geografico/CuidadoMental_departamento.png) | ![Camas por departamento y naturaleza jurídica](reports/figures/03_04_analisis_geografico/camas_naturaleza_departamento.png) |

Las cifras no tienen en cuenta la población de cada departamento. El análisis completo está en el [notebook 03-04](notebooks/03_04_analisis_geografico.ipynb).

## Proyecto final: rendimiento de estudiantes

¿Se puede predecir si un estudiante aprobará a partir de su contexto, sin conocer sus notas? Uso el dataset [Students Performance in Exams](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams), con 1.000 estudiantes.

| Según el tipo de almuerzo | Según el curso de preparación |
| :---: | :---: |
| ![Calificaciones según el tipo de almuerzo](reports/figures/08_proyecto_final/calificaciones_almuerzo.png) | ![Calificaciones según el curso de preparación](reports/figures/08_proyecto_final/calificaciones_curso.png) |
| **Comparación de los modelos** | **Importancia de las variables** |
| ![Accuracy de cada modelo](reports/figures/08_proyecto_final/comparacion_modelos.png) | ![Importancia de las variables en Random Forest](reports/figures/08_proyecto_final/importancia_variables.png) |

- **Solo en parte:** el mejor modelo, la Regresión Logística, acierta el 65 % de las veces, frente al 54 % de predecir siempre el resultado más común.
- Las variables más útiles para predecir son el curso de preparación y el tipo de almuerzo. Es una asociación, no una causa.

El desarrollo completo está en el [notebook 08](notebooks/08_proyecto_final.ipynb).

## Notebooks

| Notebook | Tema | Herramientas |
| --- | --- | --- |
| [01](notebooks/01_carga_datos_csv.ipynb) | Carga y exploración de datos CSV | pandas, Matplotlib |
| [02](notebooks/02_visualizacion_salud.ipynb) | Visualización de la capacidad instalada en salud | pandas, Matplotlib |
| [03-04](notebooks/03_04_analisis_geografico.ipynb) | Análisis geográfico por departamento | GeoPandas, Folium |
| [05](notebooks/05_postgresql.ipynb) | Carga y consulta en una base de datos | PostgreSQL, SQLAlchemy |
| [06](notebooks/06_api_alpha_vantage.ipynb) | Obtención de datos desde la API de Alpha Vantage | requests, Plotly |
| [07](notebooks/07_data_wrangling.ipynb) | Limpieza de datos y detección de outliers | Seaborn, scikit-learn |
| [08](notebooks/08_proyecto_final.ipynb) | Proyecto final: rendimiento de estudiantes | scikit-learn, XGBoost |

## Estructura

```text
├── bin/         Scripts ejecutables
├── data/        Datos originales (raw) y geográficos (external)
├── docs/        Notas y retroalimentación de las actividades
├── notebooks/   Entregas del bootcamp, en orden
├── reports/     Gráficas exportadas
├── src/         Código compartido por los notebooks (paquete proyectos_bit)
└── pyproject.toml
```

## Instalación

En Windows (PowerShell), desde la raíz del repositorio:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e .
python bin/verificar_datos.py
jupyter lab
```

Los notebooks 05 y 06 necesitan credenciales: copia `.env.example` como `.env` y complétalo.

## Contribuciones

Invito a toda la comunidad a revisar mi trabajo, proporcionar retroalimentación y compartir sugerencias o correcciones que puedan ayudarme a mejorar. Valoro mucho el apoyo de otros profesionales y entusiastas del análisis de datos. Si te gusta lo que ves, no dudes en darle una estrellita a este repositorio en GitHub.

<div align="center">

**¡Tu apoyo es muy importante para mí!**

<img src="https://raw.githubusercontent.com/ShahriarShafin/ShahriarShafin/main/Assets/handshake.gif" width="100" alt="Apretón de manos">

</div>
