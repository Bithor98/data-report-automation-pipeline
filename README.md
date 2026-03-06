Data Report Automation Pipeline

Pipeline de automatización de datos desarrollado en Python que procesa datasets, limpia información, calcula métricas y genera reportes analíticos automáticamente.

El objetivo del proyecto es simular una herramienta sencilla de automatización de reporting de datos, útil en contextos de análisis de negocio o procesamiento de datasets.

Funcionalidades

El pipeline realiza automáticamente las siguientes etapas:

Ingestión de datos desde archivo CSV

Limpieza de datos (duplicados y valores nulos)

Transformación y agregación de datos

Cálculo de métricas por producto

Generación de dataset analítico

Creación de gráfico de ingresos por producto

Estructura del proyecto
```
data-report-automation
│
├── data
│   └── sales_data.csv
│
├── output
│   ├── cleaned_data.csv
│   ├── sales_report.csv
│   └── revenue_by_product.png
│
├── src
│   ├── clean_data.py
│   ├── generate_report.py
│   ├── plot_report.py
│   └── main.py
│
├── requirements.txt
└── README.md
Tecnologías utilizadas
```
Python

Pandas

Matplotlib

CSV data processing

Ejecución

Instalar dependencias:

pip install -r requirements.txt

Ejecutar el pipeline:

python src/main.py

El sistema generará automáticamente los datasets procesados y el gráfico en la carpeta output.

Resultados generados

Dataset limpio

Reporte agregado de ventas

Gráfico de ingresos por producto