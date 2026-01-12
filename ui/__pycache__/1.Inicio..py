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
        st.error("❌ Faltan columnas esenciales (total_revenue, avg_price_per_room, booking_status) en el archivo CSV.")
