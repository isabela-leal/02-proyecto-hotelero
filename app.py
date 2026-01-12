import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import numpy as np
import warnings

# --- Configuración de la página (from config.py) ---
PAGE_CONFIG = {
    "page_title": "Ganancias de hotel dashboard",
    "page_icon": "🏨",
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}
st.set_page_config(**PAGE_CONFIG)

# --- Paleta de colores (from config.py) ---
PALETTE = ["#A5C9CA", "#E7F6F2", "#F8EDE3", "#F6D7A7", "#F2B6A0"]

# --- Carga de datos (from data_loader.py) ---
@st.cache_data
def load_data():
    data_path_1 = Path("hotel_reservations_clean.csv")
    data_path_2 = Path("data/hotel_reservations_clean.csv")

    if data_path_1.exists():
        df = pd.read_csv(data_path_1)
    elif data_path_2.exists():
        df = pd.read_csv(data_path_2)
    else:
        st.error("Error: No se pudo encontrar 'hotel_reservations_clean.csv' en el directorio raíz ni en la carpeta '/data'.")
        st.stop()

    if 'Year' in df.columns:
        df['Year'] = df['Year'].astype(int)

    return df

# --- Entrenamiento del modelo (Movido aquí y cacheado) ---
@st.cache_resource
def train_model(df):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", category=UserWarning)

        df_model = df.copy()
        encoders = {}

        # Target
        if "booking_status" in df_model.columns:
            df_model["booking_status"] = df_model["booking_status"].apply(lambda x: 1 if x == "Canceled" else 0)
        else:
            st.error("Falta la columna 'booking_status' en el dataset.")
            return None, None, None

        cat_features = ["room_type_reserved", "market_segment_type"]
        for col in cat_features:
            if col in df_model.columns:
                le = LabelEncoder()
                df_model[col] = le.fit_transform(df_model[col].astype(str))
                encoders[col] = le
            else:
                st.error(f"Falta la columna categórica requerida: {col}")
                return None, None, None

        features_for_model = [
            "lead_time",
            "avg_price_per_room",
            "no_of_adults",
            "no_of_children",
            "room_type_reserved",
            "market_segment_type",
            "repeated_guest"
        ]

        missing_cols = [col for col in features_for_model if col not in df_model.columns]
        if missing_cols:
            st.error(f"Faltan columnas en el DataFrame para entrenar el modelo: {', '.join(missing_cols)}")
            return None, None, None

        X = df_model[features_for_model]
        y = df_model["booking_status"]

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
        model.fit(X_train, y_train)

        return model, encoders, features_for_model

# --- Cargar datos e inicializar ---
df = load_data()
model, encoders, features_for_model = train_model(df)

# --- Barra lateral (from app_pr.py) ---
with st.sidebar:
    st.title("🏨 Panel de control hotelero")
    st.markdown("---")

    page = st.radio(
        "Ir a",
        (
            "🏠 Inicio",
            "💰 Gestion de ingresos",
            "📉 Cancelaciones",
            "📊 Precio y ocupacion",
            "📅 Estacionalidad y temporadas",
            "🔮 Predicción de cancelaciones",
            "🧠 Insights y conclusiones"
        ),
    )

    st.markdown("---")
    st.info("Utiliza el menú para navegar entre las diferentes secciones del análisis.")
    st.markdown("---")

# --- 1. Inicio ---
if page == "🏠 Inicio":
    st.title("🏨 Dashboard de reservas y rentabilidad hotelera")
    st.markdown("""
    Bienvenido al **Panel de Control Hotelero**, una herramienta interactiva que analiza métricas 
    de rendimiento del hotel: **ingresos, precios, cancelaciones y comportamiento del cliente.**
    """)
    st.markdown("""
    - `booking_status`: estado de la reserva (Cancelada / No cancelada)  
    - `avg_price_per_room`: precio promedio por habitación  
    - `market_segment_type`: canal de reserva  
    - `room_type_reserved`: tipo de habitación  
    - `lead_time`: anticipación de la reserva  
    - `total_revenue`: ingreso total generado
    """)
    st.markdown("---")
    st.subheader("📁 Descripción del Dataset")
    st.write(f"**Número de registros:** {df.shape[0]:,}")
    st.write(f"**Número de variables:** {df.shape[1]}")

    with st.expander("📊 Vista Previa de los Datos"):
        st.dataframe(df.head())

    st.markdown("---")
    st.subheader("🎯 Contexto General")

    if all(col in df.columns for col in ["total_revenue", "avg_price_per_room", "booking_status"]):
        total_revenue = df["total_revenue"].sum()
        avg_price_per_room = df["avg_price_per_room"].mean()
        total_bookings = len(df)
        cancel_rate = df["booking_status"].value_counts(normalize=True).get("Canceled", 0) * 100

        col1, col2, col3 = st.columns(3)
        col1.metric("💰 Ingreso total", f"{total_revenue:,.0f} €")
        col2.metric("📅 Reservas totales", f"{total_bookings:,}")
        col3.metric("🏨 Precio promedio por noche", f"{avg_price_per_room:.2f} €")

        st.markdown(
            f"<p style='text-align:center; color:#86A8CF;'>📉 Tasa de cancelación: <b>{cancel_rate:.2f}%</b></p>",
            unsafe_allow_html=True
        )
    else:
        st.error("❌ Faltan columnas esenciales (total_revenue, avg_price_per_room, booking_status) en el archivo CSV.")
    st.markdown("""
                Nuestros objetivos es responder estas preguntas para poder mejorar la rentabilidad del hotel:

                -¿Que factores afectan a las cancelaciones de las reservas?

                -¿Cuales son los meses o temporadas mas rentables?

                -¿Que perfiles de clientes genera mas ingresos?

                -¿Que oportunidades existen para ajustar precios o promociones?

                """)

# --- 2. Gestion de ingresos ---
elif page == "💰 Gestion de ingresos":
    st.header("💰 Gestion de ingresos")
    st.markdown("Analiza el desempeño de ingresos por tipo de habitación y canal de venta.")

    col1, col2 = st.columns(2)
    with col1:
        if "room_type_reserved" in df.columns and "total_revenue" in df.columns:
            rev_room = df.groupby("room_type_reserved")["total_revenue"].sum().reset_index()
            fig = px.bar(rev_room, x="room_type_reserved", y="total_revenue", color="room_type_reserved",
                            title="Ingresos por tipo de habitación", template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Faltan columnas 'room_type_reserved' o 'total_revenue' para este gráfico.")
    with col2:
        if "market_segment_type" in df.columns and "total_revenue" in df.columns:
            rev_channel = df.groupby("market_segment_type")["total_revenue"].sum().reset_index()
            fig2 = px.bar(rev_channel, x="market_segment_type", y="total_revenue", color="market_segment_type",
                            title="Ingresos por canal de reserva", template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig2, use_container_width=True)
            st.markdown("""
**📈 Conclusión:**  
Las habitaciones de tipo Room Type 1 y Room Type 4 generan los mayores ingresos totales, 
mientras que el canal **Online** y las reservas **corporativas** son los más rentables.
""")
        else:
            st.warning("Faltan columnas 'market_segment_type' o 'total_revenue' para este gráfico.")

# --- 3. Cancelaciones ---
elif page == "📉 Cancelaciones":
    st.header("📉 Análisis de cancelaciones")
    tab1, tab2 = st.tabs(["💡 Tasa por canal", "⏳ Plazo de entrega"])
    with tab1:
        if "market_segment_type" in df.columns and "booking_status" in df.columns:
            cancel_channel = df.groupby(["market_segment_type", "booking_status"]).size().reset_index(name="count")
            fig3 = px.bar(cancel_channel, x="market_segment_type", y="count", color="booking_status",
                            barmode="group", title="Cancelaciones por Canal de Reserva",
                            template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig3, use_container_width=True)
        else:
            st.warning("Faltan columnas para el análisis de cancelaciones por canal.")
        st.markdown("""
**📉 Conclusión:**  
Las cancelaciones son más frecuentes en los canales *Online* y *Offline*.
""")
    with tab2:
        if "lead_time" in df.columns and "booking_status" in df.columns:
            fig4 = px.box(df, x="booking_status", y="lead_time", color="booking_status",
                            title="Lead Time según Estado de Reserva", template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig4, use_container_width=True)
        else:
            st.warning("Faltan columnas para el análisis de lead time.")
        st.markdown("""
**📉 Conclusión:**  
Las cancelaciones con más tiempo de anticipacion tienen mayor probabilidad de ser canceladas*.
""")

# --- 4. Precio y ocupacion ---
elif page == "📊 Precio y ocupacion":
    st.header("📊 Estrategias de precio y ocupación")
    col1, col2 = st.columns(2)
    with col1:
        if "advance_category" in df.columns and "avg_price_per_room" in df.columns:
            fig5 = px.box(df, x="advance_category", y="avg_price_per_room", color="advance_category",
                            title="Precio promedio según anticipación", template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig5, use_container_width=True)
        else:
            st.warning("Faltan columnas 'advance_category' o 'avg_price_per_room' para el gráfico de anticipación.")
    with col2:
        if "price_segment" in df.columns and "total_revenue" in df.columns:
            occ_price = df.groupby("price_segment")["total_revenue"].sum().reset_index()
            fig6 = px.scatter(
                occ_price,
                x="price_segment",
                y="total_revenue",
                size="total_revenue",
                color="price_segment",
                title="Relación entre Precio y Rentabilidad",
                template="plotly_white",
                color_discrete_sequence=PALETTE
            )
            st.plotly_chart(fig6, use_container_width=True)
        else:
            st.warning("⚠️ Faltan columnas 'price_segment' o 'total_revenue' para el gráfico de rentabilidad.")
    if st.session_state.get("conclusion_rentabilidad_shown") != True:
        st.markdown("""
        **💡 Conclusión:**  
        Los precios más altos no siempre reducen la demanda: el segmento de **precio medio-alto** logra un equilibrio entre 
        ocupación y rentabilidad.
        """)
        st.session_state["conclusion_rentabilidad_shown"] = True

# --- 5 Estacionalidad y temporadas ---
if page == "📅 Estacionalidad y temporadas":
    st.header("📅 Estacionalidad y temporadas rentables")
    st.markdown("""
    Analiza cómo varían los **ingresos** y la **ocupación** a lo largo del año.
    """)



    # -------------------------------
    # Gráfico de distribución de precios por segmento (Plotly)
    # -------------------------------
    # (El resto del código de la página se mantiene igual)
    if "price_segment" in df.columns:
        fig_segment = px.box(
            df,
            x="price_segment",
            y="avg_price_per_room",
            color="price_segment",
            title="📊 Distribución de Precios por Segmento",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_segment.update_layout(
            xaxis_title="Segmento de precio",
            yaxis_title="Precio promedio por habitación (€)",
            showlegend=False,
            title_x=0.5
        )
        st.plotly_chart(fig_segment, use_container_width=True)
    else:
        st.info("ℹ️ No se encontró la columna 'price_segment'.")

    # -------------------------------
    # Conclusión
    # -------------------------------
    with st.expander("💬 Conclusión del análisis"):
        st.markdown("""
        **📅 Conclusión:**  
        Se observa una concentración de ingresos en los meses de verano (junio a agosto).
        """)

# --- 6. Predicción ---
elif page == "🔮 Predicción de cancelaciones":
    st.header("🔮 Predicción de cancelaciones")
    st.markdown("Predice la probabilidad de cancelación de una reserva según sus características.")

    if model and encoders and features_for_model:
        st.subheader("🧾 Ingrese los datos de una reserva:")

        col1, col2 = st.columns(2)
        with col1:
            lead_time = st.slider("Plazo de entrega (días entre reserva y check-in)", 0, 400, 60)
            avg_price = st.number_input("Precio promedio por habitación (€)", 0.0, 500.0, 80.0, step=10.0)
            adults = st.number_input("Adultos", 1, 5, 2)
            children = st.number_input("Niños", 0, 5, 0)
        with col2:
            room_type = st.selectbox("Tipo de habitación", df["room_type_reserved"].unique())
            market_segment = st.selectbox("Canal de reserva", df["market_segment_type"].unique())
            repeated_guest_str = st.selectbox("¿Cliente recurrente?", ["No", "Yes"])

        if st.button("🔍 Predecir cancelación"):
            try:
                room_type_encoded = encoders["room_type_reserved"].transform([room_type])[0]
                market_segment_encoded = encoders["market_segment_type"].transform([market_segment])[0]
                repeated_guest_encoded = 1 if repeated_guest_str == "Yes" else 0

                input_data_dict = {
                    "lead_time": lead_time,
                    "avg_price_per_room": avg_price,
                    "no_of_adults": adults,
                    "no_of_children": children,
                    "room_type_reserved": room_type_encoded,
                    "market_segment_type": market_segment_encoded,
                    "repeated_guest": repeated_guest_encoded,
                }

                input_data = pd.DataFrame([input_data_dict])[features_for_model]
                pred_proba = model.predict_proba(input_data)[0][1]

                st.metric("Probabilidad de cancelación", f"{pred_proba*100:.1f}%")
                if pred_proba > 0.6:
                    st.error("⚠️ Alta probabilidad de cancelación — revisar políticas de depósito o incentivos.")
                elif pred_proba > 0.3:
                    st.warning("🟠 Riesgo medio — se sugiere comunicación proactiva con el cliente.")
                else:
                    st.success("✅ Baja probabilidad de cancelación — reserva estable.")

            except Exception as e:
                st.error(f"Error al realizar la predicción: {e}")
                st.exception(e)
    else:
        st.error("El modelo predictivo no pudo ser cargado o entrenado. Revise los datos y las columnas.")

# --- 7. Conclusiones ---
elif page == "🧠 Insights y conclusiones":
    st.header("🧠 Insights de negocio y recomendaciones")
    st.success("""
    💡 **Conclusiones:**
    - Los factores de cancelacion que afectan a las reservas son: lead_time, canal de reserva y precio promedio.
    - Los clientes corporativos y con reservas anticipadas presentan menor tasa de cancelación y mayor rentabilidad.
    - Los meses mas rentables son de agosto a octubre. Mientras los que menos son de enero a marzo. 
    - Los precios altos no siempre implican menor ocupación: depende del segmento y del canal.
    - La predicción de cancelaciones permite ajustar estrategias de revenue y comunicación proactiva.
    """)
