# main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mlflow
import pandas as pd
import os

app = FastAPI(title="Iris Classifier API")

# Parametros para cargar el modelo de MLflow Model Registry
MODEL_NAME = "IrisRandomForestClassifier"
MODEL_VERSION = "latest" 

# Cargar el modelo al iniciar la aplicacion (para eficiencia)
try:
    # Carga el modelo registrado. Si usas un servidor remoto de MLflow,
    # el URI de tracking debe configurarse antes del despliegue.
    model = mlflow.pyfunc.load_model(model_uri=f"models:/{MODEL_NAME}/{MODEL_VERSION}")
except Exception as e:
    print(f"ERROR: No se pudo cargar el modelo: {e}")
    model = None 

# Define el esquema de entrada usando Pydantic
class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/")
async def root():
    # Endpoint de salud para Kubernetes (Health Check)
    return {"message": "Iris Classifier API is running!"}

@app.post("/predict")
async def predict_iris(features: IrisFeatures):
    if model is None:
        raise HTTPException(status_code=500, detail="El modelo no esta operativo.")
    
    try:
        # Convierte el input Pydantic a un DataFrame de Pandas
        input_df = pd.DataFrame([features.dict()])
        
        # Realiza la prediccion y la convierte a una lista
        prediction = model.predict(input_df).tolist()
        
        return {"prediction": prediction}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error durante la prediccion: {str(e)}")