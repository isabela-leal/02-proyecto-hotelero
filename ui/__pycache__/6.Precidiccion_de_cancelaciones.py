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
