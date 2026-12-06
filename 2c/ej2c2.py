"""
Enunciado:
Desarrolla un conjunto de funciones para realizar análisis estadístico sobre un conjunto de datos de calificaciones de
estudiantes utilizando Pandas. El objetivo es proporcionar una visión comprensiva del rendimiento de los estudiantes a
través del análisis de sus calificaciones almacenadas en un archivo CSV. Para ello, se compararán dos enfoques de
análisis descriptivo: uno mediante una función personalizada y otro utilizando la función describe de Pandas.

Las funciones a desarrollar son:
- Leer un archivo CSV y convertirlo en un DataFrame:
    read_csv_basic(file_path: str) -> pd.DataFrame
- Realizar una descripción estadística personalizada del DataFrame:
    custom_dataframe_describe(df: pd.DataFrame) -> pd.DataFrame
    Esta función debe calcular la media, mediana, desviación estándar, mínimo, máximo, y los cuartiles del DataFrame
    proporcionado.
- Utilizar la función describe de Pandas para obtener estadísticas descriptivas del DataFrame:
    pandas_dataframe_describe(df: pd.DataFrame) -> pd.DataFrame

Parámetros:
- file_path (str): Ruta del archivo CSV que contiene los datos de calificaciones.
- df (pd.DataFrame): DataFrame de pandas que contiene los datos.

Ejemplo:
    archivo_csv_path = 'data/grades.csv'
    dataframe = read_csv_basic(archivo_csv_path)

    print("Custom DataFrame:")
    print(custom_dataframe_describe(dataframe))

    print("\nDataFrame with Pandas:")
    print(pandas_dataframe_describe(dataframe))

Salida esperada:
- DataFrame que muestra la descripción estadística realizada manualmente de las calificaciones, incluyendo la media,
mediana, desviación estándar, mínimo, máximo, y los cuartiles para cada columna del conjunto de datos.
- DataFrame generado por la función describe de Pandas, que proporciona un resumen estadístico similar al anterior,
facilitando la comparación entre ambos enfoques.
"""

from pathlib import Path
import pandas as pd
import numpy as np


def read_csv_basic(file_path: str) -> pd.DataFrame:
    return pd.read_csv(file_path)


def custom_dataframe_describe(df: pd.DataFrame) -> pd.DataFrame:
    # Ens quedem només amb les columnes numèriques
    # (traiem 'Name', que és text)
    numeric_df = df.select_dtypes(include=np.number)

    # Calculem cada estadística per a totes les columnes alhora.
    # Cada resultat és una Series: un valor per assignatura
    statistics = {
        "count": numeric_df.count(),          # quantes notes hi ha
        "mean": numeric_df.mean(),            # mitjana
        "median": numeric_df.median(),        # mediana (valor del mig)
        "std": numeric_df.std(),              # desviació estàndard
        "min": numeric_df.min(),              # nota mínima
        "25%": numeric_df.quantile(0.25),     # primer quartil
        "50%": numeric_df.quantile(0.50),     # segon quartil (= mediana)
        "75%": numeric_df.quantile(0.75),     # tercer quartil
        "max": numeric_df.max(),              # nota màxima
    }

    # pd.DataFrame(statistics) posa les estadístiques com a columnes;
    # amb .T (transposar) les passem a files, com fa describe().
    # astype(float) fa que tots els valors siguin decimals
    return pd.DataFrame(statistics).T.astype(float)


def pandas_dataframe_describe(df: pd.DataFrame) -> pd.DataFrame:
    # describe() calcula automàticament les estadístiques principals
    return df.describe()


if __name__ == "__main__":
    file_path = Path(__file__).parent / "data/grades.csv"
    df = read_csv_basic(file_path)

    print("=== Estadístiques personalitzades ===")
    print(custom_dataframe_describe(df))

    print("=== describe() de pandas ===")
    print(pandas_dataframe_describe(df))


# Para probar el código, descomenta las siguientes líneas
# if __name__ == "__main__":
#     current_dir = Path(__file__).parent
#     FILE_PATH = current_dir / "data/grades.csv"
#     dataframe = read_csv_basic(FILE_PATH)

#     print("Custom Describe of the DataFrame:")
#     print(custom_dataframe_describe(dataframe), end="\n\n")

#     print("Pandas Describe of the DataFrame:")
#     print(pandas_dataframe_describe(dataframe))
