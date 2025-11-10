FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
# Use HTTP shim so Cloud Run health checks succeed (container must listen on $PORT)
CMD ["python", "/app/http_shim.py"]