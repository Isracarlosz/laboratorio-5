# Contenido de Dockerfile

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia todos los archivos del proyecto 
COPY . .

EXPOSE 5000

CMD ["python3", "run.py"]

# FIN DE Dockerfile