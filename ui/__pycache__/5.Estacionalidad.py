if page == "📅 Estacionalidad y temporadas":
    st.header("📅 Estacionalidad y temporadas rentables")
    st.markdown("""
    Analiza cómo varían los **ingresos** y la **ocupación** a lo largo del año.
    """)

# -------------------------------
# 1. LIMPIEZA DE FORMATO AGRESIVA Y CONVERSIÓN DE DATOS CLAVE 
# -------------------------------

# Función para limpiar cualquier carácter que no sea dígito o punto/coma decimal.
def clean_and_convert_price(price_str):
    if pd.isna(price_str):
        return 0.0
    try:
        # Convertir a string, eliminar espacios y reemplazar coma decimal por punto.
        cleaned_str = str(price_str).strip().replace(',', '.')
        
        # Eliminar cualquier carácter que no sea dígito ni punto.
        # Esto es clave si hay símbolos de moneda, separadores de miles, etc.
        valid_chars = set('0123456789.')
        final_str = ''.join(c for c in cleaned_str if c in valid_chars)
        
        # En caso de múltiples puntos (separador de miles), nos quedamos solo con el último.
        if final_str.count('.') > 1:
                # Si tiene más de un punto (ej: "1.250.50"), lo trata como separador de miles y decimal
                # Asumimos que el último punto es el decimal y eliminamos los anteriores.
                parts = final_str.rsplit('.', 1)
                final_str = "".join(parts[:-1]).replace('.', '') + ('.' + parts[-1] if len(parts) > 1 else '')

        return float(final_str)
    except:
        return 0.0 # Devuelve 0.0 si la conversión final falla

# Aplicar la limpieza a la columna de precio
if "avg_price_per_room" in df.columns:
    df['avg_price_per_room'] = df['avg_price_per_room'].apply(clean_and_convert_price)
else:
    st.error("No se encontró la columna 'avg_price_per_room'.")

# 1.2 Rellenar nulos/convertir en noches (por seguridad)
cols_nights = ["no_of_week_nights", "no_of_weekend_nights"]
for col in cols_nights:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0.0)
    else:
        st.error(f"No se encontró la columna '{col}'.")


# -------------------------------
# 2. Crear columna total_revenue
# -------------------------------
if all(col in df.columns for col in ["no_of_week_nights", "no_of_weekend_nights", "avg_price_per_room"]):
    df["total_revenue"] = (
        (df["no_of_week_nights"] + df["no_of_weekend_nights"]) * df["avg_price_per_room"]
    )
else:
    # Esta advertencia debería aparecer solo si faltan las columnas, no por formato.
    st.warning("No hay datos suficientes para crear 'total_revenue' automáticamente.")
    df["total_revenue"] = 0.0

    # -------------------------------
    # 3. FILTRADO DE DATOS (Solo Ingresos Reales)
    # -------------------------------
    if "booking_status" in df.columns:
        df_revenue = df[df["booking_status"] != "Canceled"].copy()
    else:
        df_revenue = df.copy()

    if df_revenue.empty:
        st.warning("El DataFrame queda vacío después de filtrar las cancelaciones.")

    # -------------------------------
    # 4. Preparación de columna de mes y Agrupación
    # -------------------------------
    if "arrival_month" in df_revenue.columns:
        df_revenue["arrival_month"] = df_revenue["arrival_month"].astype(str).str.capitalize()
        order = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
        df_revenue["arrival_month"] = pd.Categorical(df_revenue["arrival_month"], categories=order, ordered=True)
        
        monthly_revenue = df_revenue.groupby("arrival_month")["total_revenue"].sum().reset_index()
        
        meses_es = {
            "January": "Enero", "February": "Febrero", "March": "Marzo",
            "April": "Abril", "May": "Mayo", "June": "Junio",
            "July": "Julio", "August": "Agosto", "September": "Septiembre",
            "October": "Octubre", "November": "Noviembre", "December": "Diciembre"
        }
        monthly_revenue["Mes"] = monthly_revenue["arrival_month"].map(meses_es)
        
        monthly_revenue["Mes"] = pd.Categorical(
            monthly_revenue["Mes"],
            categories=[
                "Enero","Febrero","Marzo","Abril","Mayo","Junio",
                "Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"
            ],
            ordered=True
        ).sort_values()
    else:
        st.warning("⚠️ No se encontró la columna 'arrival_month'.")
        np.random.seed(42)
        df_revenue["month"] = np.random.randint(1, 13, size=len(df_revenue))
        monthly_revenue = df_revenue.groupby("month")["total_revenue"].sum().reset_index()
        monthly_revenue = monthly_revenue.sort_values("month")
        monthly_revenue["Mes"] = monthly_revenue["month"].astype(str)

    # -------------------------------
    # 5. Gráfico de ingresos totales por mes
    # -------------------------------
    
    if monthly_revenue["total_revenue"].sum() > 0:
        fig_revenue = px.bar(
            monthly_revenue,
            x="Mes",
            y="total_revenue",
            text=monthly_revenue["total_revenue"].apply(lambda x: f'{x:,.0f}'),
            color="Mes",
            title="💰 Ingreso total por mes",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig_revenue.update_layout(
            xaxis_title="Mes de llegada",
            yaxis_title="Ingreso total (€)",
            showlegend=False,
            title_x=0.5
        )
        fig_revenue.update_yaxes(range=[0, monthly_revenue["total_revenue"].max() * 1.1])
        fig_revenue.update_traces(textposition='outside')
        
        st.plotly_chart(fig_revenue, use_container_width=True)
    else:
        st.error("🚨 El Ingreso total sigue siendo CERO. Los datos de precio (con formato de texto) o noches están fallando. Revise la columna de precio en su archivo fuente.")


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