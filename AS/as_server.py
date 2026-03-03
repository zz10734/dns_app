import socket
import os

DB_FILE = "dns_records.txt"

def handle_as():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('0.0.0.0', 53533))
    print("AS Server started on UDP 53533...", flush=True)

    while True:
        data, addr = sock.recvfrom(1024)
        message = data.decode().strip().split('\n')
        
        # Registration (4 fields)
        if len(message) == 4:
            print(f"Registration received from {addr}", flush=True)
            with open(DB_FILE, "a") as f:
                f.write(data.decode() + "\n---\n")
            
        # Query (2 fields)
        elif len(message) == 2:
            query_name = message[1].split('=')[1]
            print(f"DNS Query received for: {query_name}", flush=True)
            response = ""
            if os.path.exists(DB_FILE):
                with open(DB_FILE, "r") as f:
                    records = f.read().split('\n---\n')
                    for record in records:
                        if f"NAME={query_name}" in record:
                            response = record.strip()
                            break
            if response:
                print(f"Responding with IP for {query_name}", flush=True)
                sock.sendto(response.encode(), addr)

if __name__ == "__main__":
    handle_as()