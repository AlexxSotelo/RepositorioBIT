
![ProyectoBIT2](https://github.com/user-attachments/assets/21feaa04-f09c-4745-bfc1-3e2cf735137c)

<div align="center">
  <h1><bold></bold>Proyectos del Bootcamp BIT</bold></h1>
</div>

<div>
  <h2><bold></bold>Sobre este proyecto</bold></h2>
  <p>Este proyecto es una recopilación de todos los trabajos y ejercicios que he realizado durante mi participación en el bootcamp de Data Analysis de BIT. 
  A través de este repositorio, busco documentar mi progreso y compartir mi aprendizaje en el campo del análisis de datos.
  Cada proyecto refleja un paso más en mi camino hacia el dominio de herramientas y técnicas fundamentales en esta área, proporcionando una visión clara de mi evolución como analista de   datos.</p>
</div>
<br>
<div>
  <ul>
  <h2>Objetivos</h2>
  <li><strong>Aprender y dominar librerías clave:</strong> Familiarizarme y mejorar mi uso de librerías esenciales como Matplotlib, pandas, Seaborn y numpy, entre otras, para la   visualización y análisis de datos.</li>
  <li><strong>Fortalecer mis habilidades de análisis:</strong> Mejorar mis capacidades analíticas mediante la aplicación de diferentes técnicas, incluyendo análisis numérico y geográfico.</li>
  <li><strong>Aplicar el conocimiento del bootcamp:</strong> Integrar y poner en práctica los conocimientos adquiridos en el plan de estudios del bootcamp de Data Analysis de BIT, con el fin de consolidar mi formación y preparación profesional.</li>
  </ul>
</div>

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

## Notebooks

| Notebook | Tema |
| --- | --- |
| [01](notebooks/01_carga_datos_csv.ipynb) | Carga de datos CSV |
| [02](notebooks/02_visualizacion_salud.ipynb) | Visualización de la capacidad instalada en salud |
| [03-04](notebooks/03_04_analisis_geografico.ipynb) | Análisis geográfico por departamento |
| [05](notebooks/05_postgresql.ipynb) | Carga y consulta en PostgreSQL |
| [06](notebooks/06_api_alpha_vantage.ipynb) | Obtención de datos desde la API de Alpha Vantage |
| [07](notebooks/07_data_wrangling.ipynb) | Limpieza de datos |
| [08](notebooks/08_proyecto_final.ipynb) | Proyecto final: rendimiento de estudiantes |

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

<br>
<br>
<div align="center">
<p>Invito a toda la comunidad a revisar mi trabajo, proporcionar retroalimentación, y compartir sugerencias o correcciones que puedan ayudarme a mejorar. 
  Valoro mucho el apoyo de otros profesionales y entusiastas del análisis de datos, por lo que estaré encantado de recibir consejos o recomendaciones que me permitan crecer en este campo. Si te gusta lo que ves, no dudes en darle una estrellita a este repositorio en GitHub. 
  <br>
  <br>
  ¡Tu apoyo es muy importante para mí!</p><br> <img src='https://raw.githubusercontent.com/ShahriarShafin/ShahriarShafin/main/Assets/handshake.gif' width="100px"></i> 
</div>
