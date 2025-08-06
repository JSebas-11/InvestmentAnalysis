# 📊 Analisis de ETF en Portafolio - ETF's Portfolio Analysis

Aplicación web desarrollada con [Streamlit](https://streamlit.io/) que permite visualizar y analizar los activos de ETFs en un portafolio de inversiones estático de forma clara, estética y funcional. Es una base pensada para personas que ya tienen definidos sus activos (ETFs) y desean explorar métricas como pesos, evolución, correlación y más, todo en un entorno visual amigable con datos desde aproximadamente Noviembre de 2021.

Web app developed with [Streamlit](https://streamlit.io/) that allows users to visualize and analyze ETF assets in a static investment portfolio in a clear, aesthetic, and functional way. It's designed for people who already have selected ETF assets and want to explore metrics like weights, progress, correlation, and more in a user-friendly environment using data from approximately November 2021 onward.

---

## 🚀 Funcionalidades principales - Main Features

- Información cruda de los activos de los ETFs a partir de sus 'holdings' obtenidos desde su página oficial (csv o xlsx).  
- Visualización en forma de tablas interactivas comparando acciones comunes o todas las acciones, obteniendo sus pesos individuales y totales.  
- Gráficos estáticos con información clave de los activos.  
- Generación de gráficos dinámicos aplicables a los ETFs a partir de campos definidos por el usuario.  
- Visualización centralizada del portafolio con métricas clave.
- Evolución de los activos (precio, volumen, rentabilidad), además de métricas como desviación estándar, varianza, rango y rango intercuartílico.  
- Cálculo y representación gráfica de correlaciones entre activos (Correlación de Pearson).  
- Navegación fluida entre secciones.  
- Diseño modular y limpio orientado al análisis.  

- Raw data of ETF assets retrieved from their official holdings files (csv or xlsx).
- Interactive tables comparing common stocks or full stock lists with individual and total weights.
- Static charts showing key information of each assets.
- User-driven dynamic chart generation for ETF metrics.
- Centralized portfolio dashboard with key metrics.
- Asset evolution (price, volume, return) and statistical metrics (std dev, variance, range, IQR).
- Correlation matrix and chart generation using Pearson correlation.
- Smooth navigation between sections.
- Modular and clean design focused on analysis.

---

## 🛠️ Librerías usadas - Libraries Used

- Streamlit  
- Pandas  
- YFinance  
- Matplotlib  
- Seaborn  
- Numpy  
- Typing  
- re
- pathlib  
- Math

---

## 🛠️ Proceso de instalación - Installation step-by-step

1. Clonar este repositorio o descargar el proyecto.
2. Tener Python 3.11+ instalado.
3. Instalar las dependencias necesarias mencionadas en la seccion anterior.
4. Navegar a la carpeta principal del proyecto (InvestmentAnalsisProject) y ejecutar:
        streamlit run main.py

(💡 Si pip install o streamlit run lanzan error prueba anteponiendo: py o py -m)

1. Clone this repository or download the project.
2. Make sure you have Python 3.11+ installed.
3. Install the required dependencies mencionated in the prevous section.
4. Navigate to the main project folder (InvestmentAnalysisProject) and run:
        streamlit run main.py

(💡 If pip install or streamlit run throws an error, try prefixing the command with py or py -m)

---

# 🖼️ Previsualizaciones - Previews

(💡 Algunas imagenes pueden perder calidad debido a que fueron redimensionadas)
(💡 Some images may lose quality because they were resized)

## Raw Data Section

![Login](screenshots/rawData.png)

---

## Tables Section

![Login](screenshots/tables.png)

---

## Charts Section

![Login](screenshots/charts1.png)

---

Ejemplo de gráfico dinámico - Dynamic chart example

![Login](screenshots/chartDyn1.png)
![Login](screenshots/chartDyn2.png)

---

## Analysis Section

![Login](screenshots/info1.png)
![Login](screenshots/info2.png)
![Login](screenshots/info3.png)
![Login](screenshots/info4.png)

---

## Correlation Section

![Login](screenshots/corr1.png)
![Login](screenshots/corr2.png)