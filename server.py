# server.py

import socket

HOST = "127.0.0.1"   # Localhost
PORT = 65432         # Non-privileged port (>1024)


def start_server():
    """
    Start a simple TCP server that accepts one client at a time,
    receives messages, and sends a response back.
    """
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Allow quick reuse of the address if you restart the server
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    try:
        # Bind the socket to the address and port
        server_socket.bind((HOST, PORT))
        print(f"[SERVER] Bound to {HOST}:{PORT}")

        # Start listening for incoming connections
        server_socket.listen()
        print(f"[SERVER] Listening for connections...")

        while True:
            try:
                # Wait for a client to connect
                conn, addr = server_socket.accept()
            except KeyboardInterrupt:
                print("\n[SERVER] KeyboardInterrupt received, shutting down server...")
                break

            print(f"[SERVER] Connected by {addr}")

            # Use a context manager so the connection is closed automatically
            with conn:
                while True:
                    try:
                        # Receive up to 1024 bytes
                        data = conn.recv(1024)
                    except ConnectionResetError:
                        print("[SERVER] Connection reset by the client.")
                        break

                    # If no data, the client closed the connection
                    if not data:
                        print("[SERVER] Client closed the connection.")
                        break

                    message = data.decode("utf-8")
                    print(f"[SERVER] Received: {message}")

                    # If the client sends 'quit', respond and close
                    if message.lower() == "quit":
                        response = "Goodbye! Closing connection."
                        conn.sendall(response.encode("utf-8"))
                        print("[SERVER] Closing connection after 'quit' command.")
                        break

                    # Normal response back to client
                    response = f"Server received: {message}"
                    conn.sendall(response.encode("utf-8"))
                    print(f"[SERVER] Sent: {response}")

        print("[SERVER] Server has been stopped.")

    except socket.error as e:
        print(f"[SERVER] Socket error: {e}")

    finally:
        # Ensure the server socket is always closed
        server_socket.close()
        print("[SERVER] Socket closed.")


if __name__ == "__main__":
    start_server()