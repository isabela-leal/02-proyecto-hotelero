import pandas as pd
from pathlib import Path

def load_data():
    # Ruta al archivo de datos - navega desde el directorio actual hasta /data/
    data_path = Path(__file__).parent.parent.parent.parent / 'data' / 'hotel_reservations_clean.csv'

    # Cargar datos desde el archivo CSV
    df = pd.read_csv(data_path)

    # Asegurar tipos de datos correctos - convertir Year a entero si existe
    if 'Year' in df.columns:
        df['Year'] = df['Year'].astype(int)

    return df
