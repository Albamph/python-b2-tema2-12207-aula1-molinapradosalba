"""
Enunciado:
Explora el análisis de datos mediante la realización de una regresión lineal y la interpolación de un conjunto de datos.
Este ejercicio se centra en el uso de scipy.optimize para llevar a cabo una regresión lineal y en la aplicación de
scipy.interpolate para la interpolación de datos.

Implementa la función linear_regression_and_interpolation(data_x, data_y) que realice lo siguiente:
    - Regresión Lineal: Ajustar una regresión lineal a los datos proporcionados.
    - Interpolación: Crear una interpolación lineal de los mismos datos.

Adicionalmente, implementa la función plot_results(data_x, data_y, results) para graficar los datos originales,
la regresión lineal y la interpolación.

Parámetros:
    - data_x (List[float]): Lista de valores en el eje x.
    - data_y (List[float]): Lista de valores en el eje y correspondientes a data_x.
    - results (Dict): Resultados de la regresión lineal e interpolación.

Ejemplo:
    - Entrada:
        data_x = np.linspace(0, 10, 100)
        data_y = 3 - data_x + 2 + np.random.normal(0, 0.5, 100) # Datos con tendencia lineal y algo de ruido
    - Ejecución:
        results = linear_regression_and_interpolation(data_x, data_y)
        plot_results(data_x, data_y, results)
    - Salida:
        Un gráfico mostrando los datos originales, la regresión lineal y la interpolación.
"""

from scipy import interpolate
from scipy import optimize
import numpy as np
import matplotlib.pyplot as plt
import typing as t


def linear_function(x, slope, intercept):
    # Equació d'una recta: y = pendent * x + ordenada a l'origen
    return slope * x + intercept


def linear_regression_and_interpolation(
    data_x: t.List[float], data_y: t.List[float]
) -> t.Dict[str, t.Any]:
    # Regressió lineal: curve_fit busca el pendent i l'ordenada
    # que fan que la recta s'ajusti millor als punts
    params, _ = optimize.curve_fit(linear_function, data_x, data_y)
    slope, intercept = params

    # Interpolació lineal: una funció que uneix els punts amb trams rectes
    interp_function = interpolate.interp1d(data_x, data_y, kind="linear")
    # L'avaluem als mateixos punts x (així té la mateixa longitud)
    interpolated_data = interp_function(data_x)

    return {
        "linear_regression": {"slope": slope, "intercept": intercept},
        "interpolated_data": interpolated_data,
    }


def plot_results(data_x: t.List[float], data_y: t.List[float],
                 results: t.Dict):
    slope = results["linear_regression"]["slope"]
    intercept = results["linear_regression"]["intercept"]

    plt.figure(figsize=(10, 6))
    # Dades originals com a punts
    plt.scatter(data_x, data_y, color="gray", s=15, label="Original data")
    # Recta de regressió
    plt.plot(data_x, linear_function(np.array(data_x), slope, intercept),
             color="red", linewidth=2, label="Linear regression")
    # Interpolació
    plt.plot(data_x, results["interpolated_data"], color="blue",
             linestyle="--", label="Linear interpolation")
    plt.title("Linear regression and interpolation")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    data_x = np.linspace(0, 10, 100)
    data_y = 3 * data_x + 2 + np.random.normal(0, 2, 100)
    results = linear_regression_and_interpolation(data_x, data_y)
    plot_results(data_x, data_y, results)


# Si quieres probar tu código, descomenta las siguientes líneas y ejecuta el script
# data_x = np.linspace(0, 10, 100)
# data_y = 3 * data_x + 2 + np.random.normal(0, 2, 100)
# results = linear_regression_and_interpolation(data_x, data_y)
# plot_results(data_x, data_y, results)
