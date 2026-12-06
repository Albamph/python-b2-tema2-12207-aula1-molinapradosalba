"""
Enunciado:
Desarrolla un conjunto de funciones para realizar y visualizar un análisis de clustering utilizando
`sklearn.cluster.KMeans` en el conjunto de datos de crédito alemán. Este conjunto de datos contiene varias
características financieras y personales de los solicitantes de crédito, y el objetivo es agrupar a los solicitantes
en k clusters basados en sus características para identificar patrones y perfiles de riesgo.

Las funciones a desarrollar son:
1. Preparar los datos: `prepare_data_for_clustering(file_path: str)` que lee el archivo CSV y prepara los datos para
   el clustering, realizando cualquier limpieza o preprocesamiento necesario.
2. Realizar el clustering con KMeans: `perform_kmeans_clustering(data, n_clusters: int)` que aplica el algoritmo KMeans
   a los datos preparados, utilizando un número específico de clusters.
3. Visualizar los resultados: `visualize_clusters(data, labels, is_testing_execution)` que visualiza los resultados del
   clustering, idealmente utilizando una reducción de dimensionalidad para representar los datos en 2D o 3D si es
   posible.

Parámetros:
    file_path (str): Ruta al archivo CSV que contiene los datos del dataset de crédito alemán.
    n_clusters (int): Número de clusters a utilizar en el análisis KMeans.

Ejemplo:
    data = prepare_data_for_clustering('./data/german_credit_data.csv')
    labels = perform_kmeans_clustering(data, 5)
    visualize_clusters(data, labels, is_testing_execution)

Salida esperada:
    Una visualización de los clusters formados por el análisis KMeans, mostrando cómo se agrupan los solicitantes de
    crédito según sus características.
"""

from pathlib import Path
from typing import Tuple
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt


def prepare_data_for_clustering(file_path: str) -> np.ndarray:
    # index_col=0: la primera columna és un índex, no una dada
    df = pd.read_csv(file_path, index_col=0)

    # Ens quedem amb les columnes numèriques
    # (Age, Job, Credit amount, Duration), que no tenen valors buits
    numeric_data = df.select_dtypes(include="number")

    # Estandarditzem: cada columna amb mitjana 0 i desviació 1.
    # El resultat és un array de NumPy
    return StandardScaler().fit_transform(numeric_data)


def perform_kmeans_clustering(data: np.ndarray, n_clusters: int) -> np.ndarray:
    # K-Means amb n_clusters grups; random_state per tenir sempre
    # el mateix resultat i n_init=10 intents per trobar els millors grups
    kmeans = KMeans(n_clusters=n_clusters, n_init=10, random_state=42)

    # fit_predict entrena el model i retorna el grup de cada client
    return kmeans.fit_predict(data)


def visualize_clusters(
    data: np.ndarray, labels: np.ndarray, is_testing_execution: bool = False
) -> Tuple[np.ndarray, plt.Figure, plt.Axes]:
    # Reduïm les dades a 2 dimensions amb PCA per poder-les dibuixar
    data_reduced = PCA(n_components=2).fit_transform(data)

    fig, ax = plt.subplots(figsize=(8, 6))
    # Cada punt és un client; el color indica el seu grup
    scatter = ax.scatter(data_reduced[:, 0], data_reduced[:, 1], c=labels,
                         cmap="viridis", alpha=0.6)
    ax.set_title("K-Means clusters (PCA 2D)")
    ax.set_xlabel("Principal component 1")
    ax.set_ylabel("Principal component 2")
    fig.colorbar(scatter, ax=ax, label="Cluster")

    # En mode test no obrim la finestra del gràfic
    if not is_testing_execution:
        plt.show()
    return data_reduced, fig, ax


if __name__ == "__main__":
    current_dir = Path(__file__).parent
    file_path = current_dir / "data/german_credit_data.csv"

    data_scaled = prepare_data_for_clustering(file_path)
    labels = perform_kmeans_clustering(data_scaled, 5)
    visualize_clusters(data_scaled, labels, False)


# Para probar el código, desconmenta las siguientes líneas
# if __name__ == '__main__':
#     current_dir = Path(__file__).parent
#     file_path = current_dir / 'data/german_credit_data.csv'
#     data = prepare_data_for_clustering(file_path)
#     labels = perform_kmeans_clustering(data, 5)
#     data_reduced, fig, ax = visualize_clusters(data, labels, False)
