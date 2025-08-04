import grpc
import time
import python_server_pb2
import python_server_pb2_grpc

def run():
    time.sleep(1)  # solo por precaución
    with grpc.insecure_channel("server:50051") as channel:
        stub = python_server_pb2_grpc.GreeterStub(channel)
        
        print("SayHello:")
        response = stub.SayHello(python_server_pb2.HelloRequest(name="Tomás"))
        print(response.message)

        print("SayHelloStream:")
        responses = stub.SayHelloStream(python_server_pb2.HelloRequest(name="Tomás"))
        for r in responses:
            print(r.message)

if __name__ == '__main__':
    run()
