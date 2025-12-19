# 📊 Dashboard de Predicción de Fuga de Clientes (Churn)

## 📌 Descripción del Proyecto
Este proyecto es una solución integral de Data Science diseñada para reducir la pérdida de clientes en una empresa de telecomunicaciones. 

Consiste en una **Aplicación Web Interactiva** que permite:
1.  **Visualizar KPIs en tiempo real** conectados a una base de datos SQL.
2.  **Predecir el riesgo de fuga** de clientes individuales utilizando modelos de Machine Learning.

🔗 **[Ver Aplicación en Vivo](https://churn-dashboard-app-qmcvr8qqsyfzts8sb4jsfm.streamlit.app)**

## 🛠️ Tecnologías Utilizadas
* **Python**: Lenguaje principal.
* **Streamlit**: Framework para el desarrollo de la web app.
* **Scikit-Learn**: Entrenamiento del modelo predictivo (Random Forest).
* **SQL (SQLite)**: Gestión y consulta de la base de datos de clientes.
* **Plotly**: Visualización de datos interactiva.
* **Pandas / NumPy**: Manipulación y análisis de datos.

## 🚀 Características Principales

### 1. Dashboard Ejecutivo
Panel de control para gerentes que muestra el estado actual de la cartera de clientes.
* Métricas clave: Total de Clientes, Tasa de Fuga, Ingresos.
* Filtros dinámicos por tipo de contrato y servicio de internet.
* Gráficos interactivos para detectar patrones de abandono.

### 2. Simulador de Riesgo (IA)
Una herramienta predictiva potenciada por Inteligencia Artificial.
* Permite ingresar datos de un cliente hipotético.
* El modelo (Random Forest) evalúa el perfil en tiempo real.
* Devuelve la **Probabilidad de Fuga (%)** y clasifica al cliente como "Seguro" o "En Riesgo".

## 📂 Estructura del Proyecto
* `app.py`: Código principal de la aplicación web.
* `churn.db`: Base de datos SQL con información histórica.
* `modelo_churn.pkl`: Modelo de IA entrenado y serializado.
* `entrenar_modelo.py`: Script utilizado para entrenar y generar el modelo.

---
*Proyecto desarrollado por Javier como parte de su Portafolio Profesional de Data Science.*