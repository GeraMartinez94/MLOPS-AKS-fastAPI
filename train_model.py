# train_model.py
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pandas as pd

if __name__ == "__main__":
    # Define el experimento de MLflow para agrupar las ejecuciones
    mlflow.set_experiment("Iris_Classifier_Experiment")

    with mlflow.start_run():
        # Carga y division de datos (estandar)
        iris = load_iris(as_frame=True)
        X = iris.data
        y = iris.target
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Entrenamiento del modelo
        model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
        model.fit(X_train, y_train)

        # Evaluacion y log de metricas
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        mlflow.log_metric("accuracy", accuracy)

        # Registro del modelo en MLflow Model Registry
        signature = mlflow.models.infer_signature(X_train, model.predict(X_train))
        
        mlflow.sklearn.log_model(
            sk_model=model,
            artifact_path="iris_model",
            registered_model_name="IrisRandomForestClassifier",
            signature=signature,
        )