import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import numpy as np

from utils.confing import PAGE_CONFING

st.set_page_config(**PAGE_CONFIG)

st.title("🏨 Análisis de datos hotelero")
st.markdown("---")

with st.sidebar:
    st.title("🏨 Panel de control hotelero")
    st.markdown("---")

page = st.radio(
        "Ir a",
        (
            "Inicio",
            "💰 Gestion de ingresos",
            "📉 Cancelaciones",
            "📊 Precio y ocupacion" ,
            "🔮 Predicción de cancelaciones",
            "🧠 Insights y conclusiones"
        ),
    )

st.markdown("---")
st.info("Utiliza el menú para navegar entre las diferentes secciones del análisis.")
st.markdown("---")
