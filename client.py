# client.py

import socket

HOST = "127.0.0.1"  # Server address (localhost)
PORT = 65432        # Server port


def run_client():
    """
    Connect to the server, send messages from user input,
    and display server responses.
    """
    # Create a TCP/IP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Try to connect to the server
        client_socket.connect((HOST, PORT))
        print(f"[CLIENT] Connected to server at {HOST}:{PORT}")
    except ConnectionRefusedError:
        # This satisfies: "Error handling when server is not running"
        print(f"[CLIENT] Connection failed. Is the server running on {HOST}:{PORT}?")
        return
    except socket.error as e:
        print(f"[CLIENT] Socket error: {e}")
        return

    try:
        while True:
            # Get message from user
            message = input("Enter message (type 'quit' to exit): ")

            # Send the message to the server
            client_socket.sendall(message.encode("utf-8"))

            # Receive response from server
            data = client_socket.recv(1024)
            if not data:
                print("[CLIENT] Server closed the connection.")
                break

            print(f"[CLIENT] Received from server: {data.decode('utf-8')}")

            if message.lower() == "quit":
                print("[CLIENT] Quit command sent. Closing connection...")
                break

    except KeyboardInterrupt:
        print("\n[CLIENT] KeyboardInterrupt received. Closing connection...")

    finally:
        client_socket.close()
        print("[CLIENT] Connection closed.")


if __name__ == "__main__":
    run_client()