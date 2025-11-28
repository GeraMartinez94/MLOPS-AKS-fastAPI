# Dockerfile

# Usa una imagen base oficial de Python (ligera y optimizada para produccion)
FROM python:3.10-slim-buster

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de requisitos e instala las dependencias.
# Esto se hace primero para aprovechar el cache de Docker.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el resto del codigo de la aplicacion (main.py, train_model.py, etc.)
COPY . .

# Expone el puerto por defecto de la API (puerto interno del contenedor)
EXPOSE 80

# Comando para correr la aplicacion con Uvicorn (servidor ASGI para FastAPI)
# 0.0.0.0 asegura que la API escuche peticiones desde fuera del contenedor.
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80"]