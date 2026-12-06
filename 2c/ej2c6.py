"""
Enunciado:
Desarrolla un conjunto de funciones para realizar y visualizar un análisis de componentes principales (PCA) utilizando
`sklearn.decomposition.PCA` en el conjunto de datos de viviendas. Este conjunto de datos contiene varias características
de viviendas en áreas suburbanas de Boston, y el objetivo es reducir la dimensionalidad de los datos para identificar
las principales componentes que explican la mayor parte de la varianza en el conjunto de datos.

Las funciones a desarrollar son:
1. Preparar los datos: `prepare_data_for_pca(file_path: str)` que lee el archivo CSV y prepara los datos eliminando
cualquier característica no numérica. Se debe saltar las primeras 14 filas del archivo CSV, que contienen información
adicional sobre el conjunto de datos.
2. Realizar PCA: `perform_pca(data, n_components: int)` que realiza PCA en los datos preparados, reduciendo a
`n_components` número de dimensiones, en este caso a 4 dimensiones.
3. Visualizar los resultados: `plot_pca_results(pca)` que visualiza los resultados de PCA, incluyendo la varianza
explicada por cada componente principal.

Parámetros:
    file_path (str): Ruta al archivo CSV que contiene los datos del dataset de viviendas.
    n_components (int): Número de componentes principales a retener en el análisis PCA.

Ejemplo de uso:
    pca = perform_pca(data, 4)
    plot_pca_results(pca)

Salida esperada:
    Una visualización de la varianza explicada por los componentes principales y, opcionalmente, una transformación de
    los datos originales proyectada en las principales componentes.
"""

from pathlib import Path
import pandas as pd
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler


def prepare_data_for_pca(file_path: str) -> pd.DataFrame:
    # Saltem les 14 primeres línies (descripcions de les columnes):
    # la línia 14 passa a ser la capçalera
    df = pd.read_csv(file_path, skiprows=14)

    # Traiem MEDV (preu de l'habitatge): és la variable objectiu,
    # no una característica per analitzar
    df = df.drop(columns=["MEDV"])

    # Ens quedem només amb les columnes numèriques
    return df.select_dtypes(include="number")


def perform_pca(data: pd.DataFrame, n_components: int) -> PCA:
    # Estandarditzem: cada columna amb mitjana 0 i desviació 1.
    # Si no, les columnes amb números grans (com TAX, ~300)
    # dominarien sobre les petites (com NOX, ~0,5)
    scaled_data = StandardScaler().fit_transform(data)

    # Creem el PCA i l'ajustem a les dades
    pca = PCA(n_components=n_components)
    pca.fit(scaled_data)
    return pca


def plot_pca_results(pca: PCA) -> tuple:
    # Proporció de la informació que recull cada component
    variance = pca.explained_variance_ratio_
    components = [f"PC{i + 1}" for i in range(len(variance))]

    fig, ax = plt.subplots(figsize=(8, 5))
    # Barres: variància de cada component
    ax.bar(components, variance, label="Individual")
    # Línia: variància acumulada (PC1, PC1+PC2, ...)
    ax.plot(components, variance.cumsum(), color="red", marker="o",
            label="Cumulative")
    ax.set_title("Explained variance by principal component")
    ax.set_xlabel("Principal component")
    ax.set_ylabel("Explained variance ratio")
    ax.legend()
    plt.show()
    return fig, ax


if __name__ == "__main__":
    file_path = Path(__file__).parent / "data/housing.csv"
    dataset = prepare_data_for_pca(file_path)
    pca = perform_pca(dataset, 4)
    _, _ = plot_pca_results(pca)


# Para probar el código, descomenta las siguientes líneas
# if __name__ == "__main__":
#     current_dir = Path(__file__).parent
#     FILE_PATH = current_dir / "data/housing.csv"
#     dataset = prepare_data_for_pca(FILE_PATH)
#     pca = perform_pca(dataset, 4)
#     _, _ = plot_pca_results(pca)
