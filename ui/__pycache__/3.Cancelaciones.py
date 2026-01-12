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
    with tab2:
        if "lead_time" in df.columns and "booking_status" in df.columns:
            fig4 = px.box(df, x="booking_status", y="lead_time", color="booking_status",
                            title="Lead Time según Estado de Reserva", template="plotly_white", color_discrete_sequence=PALETTE)
            st.plotly_chart(fig4, use_container_width=True)
        else:
            st.warning("Faltan columnas para el análisis de lead time.")
        st.markdown("""
**📉 Conclusión:**  
Las cancelaciones son más frecuentes en los canales *Online* y *Complementary*.
""")