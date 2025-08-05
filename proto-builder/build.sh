#!/bin/sh
set -e

echo "📁 Working dir: $(pwd)"
echo "📄 Files in proto/:"
ls -l /proto

pip install --no-cache-dir grpcio-tools

python -m grpc_tools.protoc \
  -I./proto \
  --python_out=/out/client \
  --grpc_python_out=/out/client \
  ./proto/python_server.proto

python -m grpc_tools.protoc \
  -I./proto \
  --python_out=/out/server \
  --grpc_python_out=/out/server \
  ./proto/python_server.proto

echo "✅ Protobuf compilado"
