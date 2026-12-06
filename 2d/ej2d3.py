"""
Enunciado:
Desarrolla un conjunto de funciones para realizar y visualizar un análisis de regresión lineal entre el número promedio
de habitaciones por vivienda (RM) y el valor medio de las viviendas ocupadas por sus propietarios (MEDV) en el conjunto
de datos de viviendas, utilizando `scipy.stats.linregress` y `matplotlib` para la visualización. El archivo CSV
'housing.csv' contiene datos relevantes para este análisis.

Las funciones a desarrollar son:
1. Realizar análisis de regresión lineal: `perform_linear_regression(data: pd.Dataframe, variable_1: str, variable_2: str)
que lee un archivo CSV y realiza una regresión lineal entre dos variables dadas, devolviendo la pendiente, la
intersección, el valor r, el valor p y el error estándar de la pendiente.
2. Graficar la regresión lineal y los puntos de datos: `plot_regression_line(data: pd.Dataframe, variable_1: str,
variable_2: str, slope: float, intercept: float)` que utiliza `matplotlib` para visualizar la línea de regresión lineal
junto con los puntos de datos de las dos variables seleccionadas.

Parámetros:
    data ( pd.Dataframe): Pandas dataframe que contiene los datos de vivienda.
    variable_1 (str): Nombre de la primera variable para el análisis de regresión (e.g., 'RM').
    variable_2 (str): Nombre de la segunda variable para el análisis de regresión (e.g., 'MEDV').
    slope (float): Pendiente de la línea de regresión lineal.
    intercept (float): Intersección de la línea de regresión lineal con el eje y.

Ejemplo de uso:
    slope, intercept, r_value, p_value, std_err = perform_linear_regression(data, 'RM', 'MEDV')
    plot_regression_line(data, 'RM', 'MEDV', slope, intercept)

Salida esperada:
    Una gráfica que muestra tanto los puntos de datos de RM vs MEDV como la línea de regresión lineal calculada.
"""

from pathlib import Path
import pandas as pd
from scipy.stats import linregress
from typing import Tuple
import numpy as np
import matplotlib.pyplot as plt


def perform_linear_regression(
    data: pd.DataFrame, variable_1: str, variable_2: str
) -> Tuple[float, float, float, float, float]:
    # linregress calcula la recta que millor s'ajusta als punts
    result = linregress(data[variable_1], data[variable_2])

    # Retornem els cinc valors com a float normals de Python
    return (
        float(result.slope),       # pendent
        float(result.intercept),   # ordenada a l'origen
        float(result.rvalue),      # coeficient de correlació r
        float(result.pvalue),      # valor p
        float(result.stderr),      # error estàndard del pendent
    )


def plot_regression_line(data: pd.DataFrame, variable_1: str,
                         variable_2: str, slope: float, intercept: float,
                         return_fig_ax_test=False):
    fig, ax = plt.subplots(figsize=(8, 6))

    # Punts de les dades
    ax.scatter(data[variable_1], data[variable_2], alpha=0.5,
               label="Data points")

    # Recta de regressió: y = pendent * x + ordenada
    x_values = np.linspace(data[variable_1].min(), data[variable_1].max(),
                           100)
    ax.plot(x_values, slope * x_values + intercept, color="red",
            label="Regression line")

    ax.set_title(f"Linear Regression between {variable_1} and {variable_2}")
    ax.set_xlabel(variable_1)
    ax.set_ylabel(variable_2)
    ax.legend()

    # En mode test no obrim la finestra del gràfic
    if not return_fig_ax_test:
        plt.show()
    return fig, ax


if __name__ == "__main__":
    current_dir = Path(__file__).parent
    data = pd.read_csv(current_dir / "data/housing.csv", skiprows=14)

    variable_1 = "RM"
    variable_2 = "MEDV"
    slope, intercept, r_value, p_value, std_err = perform_linear_regression(
        data, variable_1, variable_2
    )
    print(f"Análisis de Regresión Lineal entre {variable_1} y {variable_2}:")
    print(f"Pendiente: {slope}")
    print(f"Intercepto: {intercept}")
    print(f"Valor r: {r_value}")
    print(f"Valor p: {p_value}")
    print(f"Error estándar: {std_err}")

    fig, ax = plot_regression_line(data, variable_1, variable_2,
                                   slope, intercept)


# Para probar el código, descomenta este código
# if __name__ == '__main__':
#     current_dir = Path(__file__).parent
#     HOUSING_CSV_PATH = current_dir / 'data/housing.csv'
#     variable_1 = 'RM'
#     variable_2 = 'MEDV'
#     data = pd.read_csv(HOUSING_CSV_PATH, skiprows=14)

#     slope, intercept, r_value, p_value, std_err = perform_linear_regression(data, variable_1, variable_2)

#     print(f'Análisis de Regresión Lineal entre {variable_1} y {variable_2}:')
#     print(f'Pendiente: {slope}, Intersección: {intercept}, Valor r: {r_value}, Valor p: {p_value},'
#         f'Error estándar: {std_err}')

#     # Graficar la línea de regresión
#     fig, ax = plot_regression_line(data, variable_1, variable_2, slope, intercept, return_fig_ax_test=False)
