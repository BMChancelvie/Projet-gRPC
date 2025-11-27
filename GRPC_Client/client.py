import grpc
import hello_pb2
import hello_pb2_grpc

# Test unary
with grpc.insecure_channel('localhost:9090') as channel:
    stub = hello_pb2_grpc.HelloServiceStub(channel)
    response = stub.SayHello(hello_pb2.HelloRequest(name="Aly"))
    print("Unary :", response.message)

print("\n--- Streaming (5 messages toutes les 2s) ---")
with grpc.insecure_channel('localhost:9090') as channel:
    stub = hello_pb2_grpc.HelloServiceStub(channel)
    for resp in stub.SayHelloStream(hello_pb2.HelloRequest(name="Aly")):
        print("→", resp.message)