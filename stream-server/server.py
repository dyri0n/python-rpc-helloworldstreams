from concurrent import futures
import time
import grpc
import python_server_pb2
import python_server_pb2_grpc
from grpc_health.v1 import health, health_pb2_grpc

class Greeter(python_server_pb2_grpc.GreeterServicer):
    def SayHello(self, request, context):
        return python_server_pb2.HelloReply(message=f"Hello, {request.name}!")

    def SayHelloStream(self, request, context):
        for i in range(5):
            yield python_server_pb2.HelloReply(message=f"Hello {request.name}, message {i + 1}")
            time.sleep(1)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    python_server_pb2_grpc.add_GreeterServicer_to_server(Greeter(), server)

    # Add health check
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    health_servicer.set("", health.health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port('[::]:50051')
    server.start()
    print("Server started at port 50051")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
