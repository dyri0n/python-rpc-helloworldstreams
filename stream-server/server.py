from concurrent import futures
import time
import grpc
import python_server_pb2
import python_server_pb2_grpc

# 1. Creamos la clase del servicio, con los métodos que el cliente puede invocar


class Greeter(python_server_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        return python_server_pb2.HelloReply(message=f"Hola, {request.name}!")

    def SayHelloStream(self, request, context):
        for i in range(3):
            yield python_server_pb2.HelloReply(message=f"[Mensaje N°{i+1}] Hola {request.name}!")
            time.sleep(1)

# 2. Creamos el servidor gRPC real que escucha en el puerto 50051


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    python_server_pb2_grpc.add_GreeterServicer_to_server(Greeter(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("🟢 Server ready on port 50051")
    server.wait_for_termination()


if __name__ == '__main__':
    serve()
