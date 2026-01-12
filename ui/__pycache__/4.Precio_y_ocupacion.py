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
