python -m grpc_tools.protoc \
  -Iproto \
  --python_out=generated \
  --grpc_python_out=generated \
  proto/python_server.proto
