elif page == "💰 Gestion de ingresos":
    st.header("💰 Gestion de ingresos")
    st.markdown("Analiza el desempeño de ingresos por tipo de habitación, canal de venta y periodo temporal.")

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
Las habitaciones de tipo *Deluxe* y *Suite* generan los mayores ingresos totales, 
mientras que el canal **Online** y las reservas **corporativas** son los más rentables.
""")
        else:
            st.warning("Faltan columnas 'market_segment_type' o 'total_revenue' para este gráfico.")