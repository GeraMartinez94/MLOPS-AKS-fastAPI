============================================================
README.md - Proyecto MLOps en Azure Kubernetes (AKS)
============================================================

## VISION GENERAL DEL PROYECTO

Este proyecto demuestra un pipeline completo de Machine Learning Operations (MLOps) que permite el despliegue automático y escalable de un modelo predictivo en la nube. Simula un entorno de producción de alto nivel, utilizando el stack de tecnologías requerido para proyectos empresariales en industrias reguladas como la farmacéutica.

### OBJETIVOS DE LA DEMOSTRACION

* Demostrar habilidades hands-on en el desarrollo web de Python para servir modelos de IA.
* Implementar un servicio web con **FastAPI** para inferencia de Machine Learning.
* Utilizar **MLflow** para la gobernanza, trazabilidad y registro formal de modelos.
* Dominar la containerización con **Docker**.
* Configurar un pipeline de **CI/CD** con **Azure DevOps (ADO)**.
* Desplegar el servicio en la nube con **Azure Kubernetes Service (AKS)** para alta disponibilidad y escalabilidad.

### STACK TECNOLOGICO

| Categoria | Tecnologia | Uso en el Proyecto |
| :--- | :--- | :--- |
| **Backend/API** | **Python (FastAPI)** | Creacion de la API REST para el servicio de prediccion. |
| **MLOps & Data** | **MLflow, Scikit-learn, Pandas** | Entrenamiento, registro y carga del modelo desde el Registry. |
| **Infraestructura** | **Docker, Kubernetes (AKS)** | Empaquetamiento y orquestacion del microservicio. |
| **Automatizacion** | **Azure DevOps (ADO)** | Implementacion de los pipelines de Integracion y Entrega Continua (CI/CD). |

---

## FASE 1 & 2: Modelo ML y API de Inferencia

Esta seccion establece el codigo base de la aplicacion.

### 1. Modelo de Clasificacion (train_model.py)

Se utiliza un modelo simple de **Random Forest** para clasificar el dataset Iris. Lo crucial de esta fase es el uso de **MLflow** para la gestion del ciclo de vida del modelo:

* **Entrenamiento:** Un clasificador Random Forest es ajustado a los datos de Iris.
* **Tracking:** Los hiperparametros y las metricas de precision son registrados.
* **Model Registry:** El modelo entrenado es serializado y **registrado formalmente** en el *MLflow Model Registry* bajo el nombre `IrisRandomForestClassifier`.

### 2. Servicio de Inferencia (API FastAPI - main.py)

Se implementa una API RESTful moderna para consumir el modelo registrado y servir predicciones.

* **Carga del Modelo:** La API utiliza `mlflow.pyfunc.load_model` para descargar la version `latest` del modelo `IrisRandomForestClassifier` directamente desde el *Model Registry*.
* **Validacion de Entrada:** Se usa **Pydantic** para definir un esquema de datos estricto (`IrisFeatures`), asegurando que la entrada del cliente sea valida.
* **Endpoints Implementados:**
    * `/`: Health check simple para validacion de vida del servicio.
    * `/predict (POST)`: Endpoint principal que recibe las caracteristicas, realiza la inferencia y devuelve la prediccion.

---

**PROXIMOS PASOS**

La siguiente etapa es **Containerizar** la aplicacion con **Docker** (Fase 3), para asegurar que se ejecute de manera consistente en cualquier entorno, el paso previo y necesario para el despliegue en Kubernetes (AKS).