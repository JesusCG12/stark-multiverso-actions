# Imagen del sistema STARK Multiverso
FROM python:3.12-slim

WORKDIR /app

COPY multiverso.py generar_informe.py ./
COPY tests ./tests

# Las pruebas se ejecutan al construir: si fallan, no hay imagen
RUN python -m unittest discover -s tests

CMD ["python", "multiverso.py"]
