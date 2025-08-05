import grpc
import python_server_pb2
import python_server_pb2_grpc
import time

def run():
    # Cliente se conecta al hostname del contenedor "server"
    with grpc.insecure_channel('server:50051') as channel:
        stub = python_server_pb2_grpc.GreeterStub(channel)

        # Llama al método SayHello
        response = stub.SayHello(python_server_pb2.HelloRequest(name="Tomás"))
        print("SayHello →", response.message)

        # Llama al método SayHelloStream (recibe varias respuestas)
        print("SayHelloStream:")
        stream = stub.SayHelloStream(python_server_pb2.HelloRequest(name="Tomás"))
        for reply in stream:
            print(" →", reply.message)

if __name__ == '__main__':
    time.sleep(2)  # espera mínima para que el server arranque
    run()
