FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
# Use the HTTP shim to ensure the container listens on $PORT for Cloud Run
CMD ["python", "/app/http_shim.py"]