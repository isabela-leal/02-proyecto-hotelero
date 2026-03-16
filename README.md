<p align="center">
  <img src="assets/cover.svg" alt="Cover - Video Game Project" style="max-width:100%; height:auto;" />
</p>

# Project: Video Game Analysis 🎮

**Exploration, cleaning, and visualization of video game sales data**

---

## 📌 Summary

This repository contains a data analysis project on video game sales using the datasets `data/vgsales.csv` and `data/vgsales_clean.csv`. The goal is to perform cleaning, statistical analysis, advanced visualizations, and deploy a small interactive dashboard.

## 🔍 Main Project Structure

- `data/` — Original and cleaned datasets (`vgsales.csv`, `vgsales_clean.csv`).
- `notebooks/` — Step-by-step notebooks: loading, EDA, cleaning, analysis, and visualizations.
- `panel/` — Panel/dashboard application (`app_pr.py`) and UI components in `panel/ui/`.
- `utils/` — Utilities for configuration and data loading (`config.py`, `data_loader.py`).

## ▶️ Quick Start

1. Install dependencies (e.g., `pip install -r requirements.txt` if available).  
2. Explore the notebooks in `notebooks/` using Jupyter.  
3. Run the dashboard: `python panel/app_pr.py`.

> 💡 Note: Make sure to have `panel` and `pandas` installed for the dashboard and notebooks.

## 🧾 Data

- Main source: `data/vgsales.csv` (original).  
- Prepared and analysis-ready version: `data/vgsales_clean.csv`.

## 🧑‍💻 Author & Contact

- Project: *01-proyecto-videojuegos* — maintained by the repository author.

---

# 02-hotel-project

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-%E2%9C%85-orange)](https://streamlit.io)

> 🏨 **Hotel Reservations Dashboard and Analysis**
>
> Project that collects, cleans, and analyzes hotel reservation data and provides an interactive **Streamlit** dashboard to explore revenue, occupancy, pricing, and predict cancellations. Includes notebooks for EDA, data preparation scripts, and a prediction model.

---

## 📚 Key Content

- **Main application:** `app.py` (Streamlit dashboard)  
- **Additional interface:** `ui/app_pr.py` (UI components)  
- **Notebooks:** `notebooks/` (EDA, cleaning, statistical analysis)  
- **Data:** `data/Hotel Reservations.csv`, `data/hotel_reservations_clean.csv`  
- **Utilities:** `utils/` (configuration and data loading)  

---

## 🚀 How to Run (Local)

1. Clone the repository:

```bash
git clone <repo-url>
cd 02-hotel-project

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

3. Install dependencies (if requirements.txt exists):
```bash
pip install -r requirements.txt

4. Run the application:
```bash
streamlit run app.py

## 🧭 Project structure
app.py
notebooks/
ui/
utils/
data/

## 🤝 Credits
Analyze and visualize hotel booking data to generate business insights and revenue management recommendations.

