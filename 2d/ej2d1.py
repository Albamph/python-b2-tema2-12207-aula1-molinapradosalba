"""
Enunciado:
Desarrolla un conjunto de funciones para analizar datos estadísticos de un conjunto de calificaciones utilizando
`scipy.stats`. Se proporciona un archivo CSV con calificaciones de estudiantes y se deberán completar las funciones
para calcular diferentes momentos estadísticos de las calificaciones.

Las funciones y estadísticas a desarrollar son:
    - Calcular el primer momento (media): calculate_mean(file_path) que lee un archivo CSV y calcula la media de las
    calificaciones.
    - Calcular el segundo momento (varianza): calculate_variance(file_path) que calcula la varianza de las
    calificaciones para entender su dispersión.
    - Calcular el tercer momento (asimetría): calculate_skewness(file_path) para evaluar la asimetría de la
    distribución de las calificaciones.
    - Calcular el cuarto momento (curtosis): calculate_kurtosis(file_path) para medir la forma de la distribución de
    las calificaciones, en particular su picudez.

Parámetros:
    file_path (str): Ruta del archivo CSV que contiene las calificaciones.

Cada función debe devolver el valor del momento estadístico calculado, permitiendo a los estudiantes comprender la
distribución de las calificaciones.

Ejemplo:
    mean = calculate_mean(calificaciones_csv_path)
    variance = calculate_variance(calificaciones_csv_path)
    skewness = calculate_skewness(calificaciones_csv_path)
    kurtosis = calculate_kurtosis(calificaciones_csv_path)

Salida esperada:
    Los valores de la media, varianza, asimetría y curtosis de las calificaciones.
"""

from pathlib import Path
import pandas as pd
from scipy import stats


def calculate_mean(file_path: str) -> float:
    # Llegim el CSV i agafem la columna de notes
    grades = pd.read_csv(file_path)["Calificaciones"]
    # Mitjana: suma de les notes / nombre de notes
    return float(grades.mean())


def calculate_variance(file_path: str) -> float:
    grades = pd.read_csv(file_path)["Calificaciones"]
    # Variància: com d'escampades estan les notes respecte a la mitjana
    return float(grades.var())


def calculate_skewness(file_path: str) -> float:
    grades = pd.read_csv(file_path)["Calificaciones"]
    # Asimetria (tercer moment): si la distribució "s'estira"
    # més cap a l'esquerra (negativa) o cap a la dreta (positiva)
    return float(stats.skew(grades))


def calculate_kurtosis(file_path: str) -> float:
    grades = pd.read_csv(file_path)["Calificaciones"]
    # Curtosi (quart moment): com de punxeguda o aplanada és
    # la distribució comparada amb una campana normal
    return float(stats.kurtosis(grades))


if __name__ == "__main__":
    current_dir = Path(__file__).parent
    file_path = current_dir / "data/calificaciones.csv"

    mean = calculate_mean(file_path)
    variance = calculate_variance(file_path)
    skewness = calculate_skewness(file_path)
    kurtosis = calculate_kurtosis(file_path)
    print(f"Media: {mean}, Varianza: {variance}, "
          f"Asimetría: {skewness}, Curtosis: {kurtosis}")


# Para probar el código, descomenta las siguientes líneas
# if __name__ == "__main__":
#     current_dir = Path(__file__).parent
#     FILE_PATH = current_dir / 'data/calificaciones.csv'
#     mean = calculate_mean(FILE_PATH)
#     variance = calculate_variance(FILE_PATH)
#     skewness = calculate_skewness(FILE_PATH)
#     kurtosis = calculate_kurtosis(FILE_PATH)

#     # Mostrar los resultados calculados
#     print(f'Media: {mean}, Varianza: {variance}, Asimetría: {skewness}, Curtosis: {kurtosis}')
