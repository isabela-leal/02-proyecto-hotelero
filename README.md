# 02-proyecto-hotelero

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-%E2%9C%85-orange)](https://streamlit.io)

> 🏨 **Dashboard y análisis de reservas hoteleras**
>
> Proyecto que recopila, limpia y analiza datos de reservas hoteleras y proporciona un panel interactivo en **Streamlit** para explorar ingresos, ocupación, precios y predecir cancelaciones. Incluye notebooks para el EDA, scripts de preparación de datos y un modelo de predicción.

---

## 📚 Contenido destacado

- **Aplicación principal:** `app.py` (dashboard en Streamlit)
- **Interfaz adicional:** `ui/app_pr.py` (componentes de la UI)
- **Notebooks:** `notebooks/` (EDA, limpieza, análisis estadístico)
- **Datos:** `data/Hotel Reservations.csv`, `data/hotel_reservations_clean.csv`
- **Utilidades:** `utils/` (configuración y carga de datos)

---

## 🚀 Cómo ejecutar (local)

1. Clona el repositorio:

```bash
git clone <repo-url>
cd 02-proyecto-hotelero
```

2. Crea y activa un entorno virtual (recomendado):

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

3. Instala dependencias (si existe `requirements.txt`):

```bash
pip install -r requirements.txt
```

Si no existe `requirements.txt`, instala las dependencias principales:

```bash
pip install streamlit pandas scikit-learn plotly jupyter
```

4. Ejecuta la aplicación:

```bash
streamlit run app.py
```

> Asegúrate de que `hotel_reservations_clean.csv` se encuentre en la raíz del repositorio o en la carpeta `data/`.

---

## 🧭 Estructura del proyecto

```
app.py
notebooks/
ui/
utils/
data/
```

---

## 🤝 Créditos

Analiza y visualiza datos de reservas hoteleras para generar insights de negocio y recomendaciones de revenue management.

---

