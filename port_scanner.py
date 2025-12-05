# port_scanner.py

import socket
import time


def scan_port(host: str, port: int, timeout: float = 1.0) -> bool:
    """
    Try to connect to a specific TCP port on the host.
    Returns True if the port is open, False otherwise.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        try:
            result = s.connect_ex((host, port))
            # connect_ex returns 0 if connection was successful
            return result == 0
        except socket.gaierror:
            # Hostname could not be resolved
            raise
        except socket.error:
            # Other socket errors (treated as closed)
            return False


def main():
    print("=== Simple Python Port Scanner ===")
    host = input("Enter target host (e.g. 127.0.0.1 or scanme.nmap.org): ").strip()

    # Get and validate port range
    try:
        start_port = int(input("Enter start port (1-65535): "))
        end_port = int(input("Enter end port (1-65535): "))
    except ValueError:
        print("[SCANNER] Invalid port number. Please enter integers only.")
        return

    if start_port < 1 or end_port > 65535 or start_port > end_port:
        print("[SCANNER] Invalid port range. Make sure 1 <= start <= end <= 65535.")
        return

    print(f"\n[SCANNER] Scanning {host} from port {start_port} to {end_port} ...")
    open_ports = []
    start_time = time.time()

    try:
        for port in range(start_port, end_port + 1):
            try:
                is_open = scan_port(host, port)
            except socket.gaierror:
                print(f"[SCANNER] Host '{host}' could not be resolved. Check the hostname.")
                return

            if is_open:
                print(f"[+] Port {port} is OPEN")
                open_ports.append(port)
            else:
                print(f"[-] Port {port} is closed")

            # Ethical scanning: small delay between requests
            time.sleep(0.05)

    except KeyboardInterrupt:
        print("\n[SCANNER] Scan interrupted by user.")

    duration = time.time() - start_time

    print("\n[SCANNER] Scan complete.")
    if open_ports:
        print(f"[SCANNER] Open ports on {host}: {open_ports}")
    else:
        print(f"[SCANNER] No open ports found on {host} in this range.")

    print(f"[SCANNER] Time taken: {duration:.2f} seconds")


if __name__ == "__main__":
    main()