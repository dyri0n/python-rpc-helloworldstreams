FROM python:3.10

WORKDIR /app

COPY . .

RUN pip install grpcio && \
    curl -L -o /usr/local/bin/grpc_health_probe \
        https://github.com/grpc-ecosystem/grpc-health-probe/releases/download/v0.4.11/grpc_health_probe-linux-amd64 && \
    chmod +x /usr/local/bin/grpc_health_probe

CMD ["python", "server.py"]
