"""
Enunciado:
Desarrolla un conjunto de funciones para realizar una clasificación de especies de flores Iris utilizando el algoritmo
Support Vector Machine (SVM) de la biblioteca sklearn. El archivo CSV 'iris_dataset.csv' contiene los datos relevantes
para este análisis, incluyendo características como el largo y ancho del sépalo y pétalo, y la especie de la flor Iris
como objetivo de clasificación.

Las funciones a desarrollar son:
1. Preparar los datos: `prepare_data(file_path: str)` que lee el archivo CSV, divide los datos en características (X)
y objetivo (y), y realiza un split de entrenamiento y prueba con una proporción de 80/20.
2. Realizar la clasificación con SVM: `perform_svm_classification(X_train, y_train, X_test, y_test)` que entrena un
modelo SVM con los datos de entrenamiento y evalúa su rendimiento con los datos de prueba, devolviendo las métricas
de precisión y un reporte de clasificación.
3. Entrenar el clasificador SVM: train_svm_classifier(X_train, y_train) toma las características y las etiquetas de
entrenamiento como entradas, entrena un clasificador de vectores de soporte (SVM) usando un kernel lineal, y devuelve
el clasificador entrenado.
4. Predecir especies: predict_species(clf, features, feature_names) recibe un clasificador SVM entrenado, un conjunto
de características numéricas y sus nombres correspondientes. Crea un DataFrame con estas características, realiza una
predicción usando el clasificador, y devuelve el nombre de la especie predicha basándose en el índice de la predicción.

Parámetros:
    file_path (str): Ruta al archivo CSV que contiene los datos del dataset Iris.
    X_train, X_test, y_train, y_test: Datos divididos para entrenamiento y pruebas.

Ejemplo de uso:
    X_train, X_test, y_train, y_test = prepare_data('iris_dataset.csv')
    accuracy, classification_report = perform_svm_classification(X_train, y_train, X_test, y_test)

Salida esperada:
    La precisión del modelo SVM en el conjunto de prueba y un reporte de clasificación que incluye precision, recall
    y f1-score para cada clase.
"""

from pathlib import Path
from typing import List, Tuple, Union
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report


def prepare_data(file_path: str) -> Tuple:
    df = pd.read_csv(file_path)

    # X = les mesures de la flor (totes les columnes menys 'target')
    X = df.drop(columns=["target"])
    # y = l'espècie que volem predir
    y = df["target"]

    # 80% per entrenar, 20% per comprovar.
    # random_state fa que la divisió sigui sempre la mateixa
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    return X_train, X_test, y_train, y_test


def perform_svm_classification(X_test, y_test, clf) -> Tuple[float, str]:
    # El model prediu l'espècie de les flors de prova
    y_pred = clf.predict(X_test)

    # Exactitud: proporció de prediccions encertades (de 0 a 1)
    accuracy = accuracy_score(y_test, y_pred)

    # Informe amb precisió, recall i F1 per a cada espècie
    report = classification_report(
        y_test, y_pred, target_names=list(target_names.values())
    )
    return float(accuracy), report


def train_svm_classifier(X_train, y_train) -> SVC:
    # Creem una SVM amb nucli lineal i l'entrenem
    clf = SVC(kernel="linear")
    clf.fit(X_train, y_train)
    return clf


def predict_species(clf: SVC, features: List[float],
                    feature_names: List[str]) -> str:
    # Fem un DataFrame d'una sola fila amb els mateixos noms de columna
    # que les dades d'entrenament
    sample = pd.DataFrame([features], columns=feature_names)

    # predict retorna una llista; agafem el primer (i únic) resultat
    prediction = clf.predict(sample)[0]

    # Convertim el número (0, 1, 2) en el nom de l'espècie
    return target_names[int(prediction)]


target_names = {0: "Iris Setosa", 1: "Iris Versicolor", 2: "Iris Virginica"}


if __name__ == "__main__":
    current_dir = Path(__file__).parent
    file_path = current_dir / "data/iris_dataset.csv"

    X_train, X_test, y_train, y_test = prepare_data(file_path)
    clf = train_svm_classifier(X_train, y_train)

    accuracy, report = perform_svm_classification(X_test, y_test, clf)
    print(f"Accuracy: {accuracy}")
    print(report)

    feature_names = ["sepal length (cm)", "sepal width (cm)",
                     "petal length (cm)", "petal width (cm)"]
    species = predict_species(clf, [5.1, 3.5, 1.4, 0.2], feature_names)
    print(f"Especie predicha: {species}")
    
# Para probar el código, descomenta este código
# if __name__ == "__main__":
#     current_dir = Path(__file__).parent
#     file_path = current_dir / 'data/iris_dataset.csv'
#     X_train, X_test, y_train, y_test = prepare_data(file_path)
#     clf = train_svm_classifier(X_train, y_train)

#     # Precisión y reporte del modelo
#     accuracy, report = perform_svm_classification(X_test, y_test, clf)
#     print(f'Precisión del modelo: {accuracy}')
#     print('Reporte de clasificación:')
#     print(report)

#     # Realizar una predicción con un nuevo conjunto de características
#     feature_names = ['sepal length (cm)', 'sepal width (cm)', 'petal length (cm)', 'petal width (cm)']
#     features = [5.1, 3.5, 1.4, 0.2]  # Ejemplo de características
#     species = predict_species(clf, features, feature_names)
#     print(f'La especie predicha es: {species}')
