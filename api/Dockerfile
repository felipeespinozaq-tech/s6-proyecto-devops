FROM python:3.12-slim

WORKDIR /app

# Utilidad curl para ejecutar verificaciones de salud en el contenedor
RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/

ENV PYTHONPATH=/app
EXPOSE 5000

CMD ["python", "src/app.py"]
