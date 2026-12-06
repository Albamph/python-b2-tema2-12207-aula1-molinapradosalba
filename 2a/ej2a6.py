"""
Enunciado:

Explora el análisis avanzado de datos y la aplicación de ajustes no lineales mediante el uso de SciPy. Este ejercicio se
centra en ajustar una función gaussiana a un conjunto de datos usando el módulo scipy.optimize.curve_fit y en calcular
la integral de esta curva con scipy.integrate.quad.

Implementar la función gaussian_fit_and_integration(data_x, data_y) que realice lo siguiente:
    Ajuste de Curva Gaussiana: Utilizar scipy.optimize.curve_fit para ajustar una curva gaussiana a los datos.
    Integración Numérica: Calcular la integral de la curva gaussiana ajustada sobre el rango de data_x utilizando
    scipy.integrate.quad.

Además, implementar la función plot_gaussian_fit(data_x, data_y, gaussian_params) para visualizar los datos originales
y la curva gaussiana ajustada.

Parámetros:
    data_x (List[float]): Lista de valores en el eje x.
    data_y (List[float]): Lista de valores en el eje y correspondientes a data_x.
    gaussian_params (Tuple[float]): Parámetros (amplitud, centro, ancho) de la curva gaussiana ajustada.

Ejemplo:
    Entrada:
        data_x = np.linspace(-5, 5, 100)
        data_y = 3 * np.exp(-(data_x - 1)**2 / (2 * 1.5**2)) + np.random.normal(0, 0.2, 100)
    Ejecución:
        gaussian_params, integral = gaussian_fit_and_integration(data_x, data_y)
        plot_gaussian_fit(data_x, data_y, gaussian_params)
    Salida:
        Un gráfico mostrando los datos originales y la curva gaussiana ajustada.
        La integral de la curva gaussiana ajustada.
"""

from scipy import optimize, integrate
import numpy as np
import matplotlib.pyplot as plt
import typing as t


def gaussian(x: float, amplitude: float, mean: float, stddev: float) -> float:
    # Fórmula de la corba de campana (gaussiana)
    return amplitude * np.exp(-((x - mean) ** 2) / (2 * stddev ** 2))


def gaussian_fit_and_integration(
    data_x: t.List[float], data_y: t.List[float]
) -> t.Tuple[t.Tuple[float], float]:
    data_x = np.array(data_x)
    data_y = np.array(data_y)

    # Valors inicials perquè curve_fit comenci a buscar a prop:
    # altura = valor màxim de y, centre = x on hi ha aquest màxim,
    # amplada = 1
    initial_guess = [np.max(data_y), data_x[np.argmax(data_y)], 1.0]

    # Busquem els paràmetres que fan que la campana s'ajusti millor
    params, _ = optimize.curve_fit(gaussian, data_x, data_y, p0=initial_guess)
    amplitude, mean, stddev = params
    # La desviació pot sortir negativa (dona la mateixa corba):
    # ens quedem amb el valor positiu
    stddev = abs(stddev)

    # Integral (àrea sota la corba) entre el mínim i el màxim de x.
    # 'args' passa la resta de paràmetres a la funció gaussian
    integral, _ = integrate.quad(
        gaussian, data_x.min(), data_x.max(), args=(amplitude, mean, stddev)
    )

    return (amplitude, mean, stddev), integral


def plot_gaussian_fit(data_x: t.List[float], data_y: t.List[float],
                      gaussian_params: t.Tuple[float]):
    amplitude, mean, stddev = gaussian_params
    # Molts punts perquè la corba es vegi suau
    x_smooth = np.linspace(min(data_x), max(data_x), 500)

    plt.figure(figsize=(10, 6))
    plt.scatter(data_x, data_y, color="gray", s=15, label="Original data")
    plt.plot(x_smooth, gaussian(x_smooth, amplitude, mean, stddev),
             color="red", linewidth=2, label="Gaussian fit")
    plt.title("Gaussian fit")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()


if __name__ == "__main__":
    data_x = np.linspace(-5, 5, 100)
    data_y = (3 * np.exp(-(data_x - 1) ** 2 / (2 * 1.5 ** 2))
              + np.random.normal(0, 0.2, 100))
    gaussian_params, integral = gaussian_fit_and_integration(data_x, data_y)
    print("Integral de la curva gaussiana ajustada:", integral)
    plot_gaussian_fit(data_x, data_y, gaussian_params)


# Si quieres probar tu código, descomenta las siguientes líneas y ejecuta el script
# data_x = np.linspace(-5, 5, 100)
# data_y = 3 * np.exp(-(data_x - 1) ** 2 / (2 * 1.5 ** 2)) + np.random.normal(0, 0.2, 100)
# gaussian_params, integral = gaussian_fit_and_integration(data_x, data_y)
# print("Integral de la curva gaussiana ajustada:", integral)
# plot_gaussian_fit(data_x, data_y, gaussian_params)
