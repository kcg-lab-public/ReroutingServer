import socket
import threading
import argparse

class TCPServer:
    def __init__(self, host='localhost', port=60606):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((host, port))
        self.server.listen(5)
        print(f"Server started on {host}:{port}")
        self.clients = []

    def broadcast(self, message, sender_socket):
        for client in self.clients:
            if client != sender_socket:
                try:
                    client.send(message)
                except:
                    self.clients.remove(client)

    def handle_client(self, client_socket):
        while True:
            try:
                message = client_socket.recv(1024)
                if not message:
                    break
                print(f"Received: {message.decode('utf-8')}")
                self.broadcast(message, client_socket)
            except:
                break
        client_socket.close()
        self.clients.remove(client_socket)
        print("Client disconnected")

    def start(self):
        while True:
            client_socket, client_address = self.server.accept()
            print(f"New connection from {client_address}")
            self.clients.append(client_socket)
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TCP Server")
    parser.add_argument("-p", "--port", type=int, default=60606, help="Port to run the server on")
    args = parser.parse_args()

    server = TCPServer(port=args.port)
    server.start()