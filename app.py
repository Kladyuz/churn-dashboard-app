import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import pickle
import numpy as np

# 1. Configuración de página
st.set_page_config(page_title="Churn Prediction App", layout="wide", page_icon="🔮")

# 2. Cargar el Modelo (El cerebro)
@st.cache_resource
def cargar_modelo():
    with open('modelo_churn.pkl', 'rb') as file:
        model = pickle.load(file)
    return model

# 3. Cargar Datos (La historia)
@st.cache_data
def cargar_datos():
    conn = sqlite3.connect('churn.db')
    df = pd.read_sql("SELECT * FROM customers", conn)
    conn.close()
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce').fillna(0)
    return df

# Inicializamos
try:
    model = cargar_modelo()
    df = cargar_datos()
except Exception as e:
    st.error(f"Error cargando archivos: {e}")
    st.stop()

# --- TÍTULO PRINCIPAL ---
st.title("🔮 Telco Churn: Análisis y Predicción")

# --- CREAR PESTAÑAS ---
tab1, tab2 = st.tabs(["📊 Dashboard Ejecutivo", "🤖 Simulador de IA"])

# ==========================================
# PESTAÑA 1: DASHBOARD (Lo que ya tenías)
# ==========================================
with tab1:
    st.header("Panorama General")
    
    # KPIs
    total_clientes = len(df)
    tasa_fuga = (df[df['Churn'] == 'Yes'].shape[0] / total_clientes) * 100
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Clientes Totales", f"{total_clientes:,}")
    c2.metric("Tasa de Fuga", f"{tasa_fuga:.1f}%")
    c3.metric("Ingreso Promedio", f"${df['MonthlyCharges'].mean():.2f}")
    
    st.markdown("---")
    
    # Gráficos
    g1, g2 = st.columns(2)
    with g1:
        st.subheader("Fuga por Contrato")
        fig_contract = px.histogram(df, x="Contract", color="Churn", barmode="group",
                                   color_discrete_map={"Yes": "red", "No": "green"})
        st.plotly_chart(fig_contract, use_container_width=True)
    
    with g2:
        st.subheader("Fuga por Internet")
        fig_internet = px.histogram(df, x="InternetService", color="Churn", barmode="group",
                                   color_discrete_map={"Yes": "red", "No": "green"})
        st.plotly_chart(fig_internet, use_container_width=True)

# ==========================================
# PESTAÑA 2: SIMULADOR (LO NUEVO)
# ==========================================
with tab2:
    st.header("🤖 Simulador de Riesgo")
    st.write("Configura un cliente hipotético y la IA calculará la probabilidad de que se vaya.")
    
    # Creamos un formulario visual
    col_input1, col_input2, col_input3 = st.columns(3)
    
    with col_input1:
        antiguedad = st.slider("Meses de Antigüedad", 0, 72, 12)
    
    with col_input2:
        pago_mensual = st.number_input("Pago Mensual ($)", 18.0, 120.0, 70.0)
        
    with col_input3:
        tipo_contrato = st.selectbox("Tipo de Contrato", ["Mes a Mes", "1 Año", "2 Años"])
        tipo_internet = st.selectbox("Tipo de Internet", ["Fibra Óptica", "DSL", "No"])

    # Botón para predecir
    if st.button("🔮 Calcular Riesgo"):
        
        # 1. Preparamos los datos igual que en el entrenamiento
        # Recordemos el orden: ['tenure', 'MonthlyCharges', 'TotalCharges', 'Contract_Month', 'Fiber_Optic']
        
        # Calculamos TotalCharges estimado (antigüedad * mes)
        total_charges = antiguedad * pago_mensual
        
        # Convertimos texto a 1/0
        es_mes_a_mes = 1 if tipo_contrato == "Mes a Mes" else 0
        es_fibra = 1 if tipo_internet == "Fibra Óptica" else 0
        
        # Creamos el array de datos
        datos_cliente = np.array([[antiguedad, pago_mensual, total_charges, es_mes_a_mes, es_fibra]])
        
        # 2. La IA piensa
        prediccion = model.predict(datos_cliente)
        probabilidad = model.predict_proba(datos_cliente)
        
        prob_fuga = probabilidad[0][1] # Probabilidad de "Yes"
        
        # 3. Mostramos resultado
        st.markdown("---")
        if prob_fuga > 0.5:
            st.error(f"🚨 ALERTA DE FUGA")
            st.write(f"Este cliente tiene un **{prob_fuga:.1%}** de probabilidad de irse.")
            st.progress(prob_fuga)
        else:
            st.success(f"✅ CLIENTE SEGURO")
            st.write(f"Solo tiene un **{prob_fuga:.1%}** de riesgo.")
            st.progress(prob_fuga)