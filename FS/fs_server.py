from flask import Flask, request
import socket

app = Flask(__name__)

def fib(n):
    if n <= 0: return 0
    if n == 1: return 1
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

@app.route('/register', methods=['PUT'])
def register():
    data = request.get_json()
    dns_msg = f"TYPE=A\nNAME={data['hostname']}\nVALUE={data['ip']}\nTTL=10"
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.sendto(dns_msg.encode(), (data['as_ip'], int(data['as_port'])))
    return "Registration Successful", 201

@app.route('/fibonacci', methods=['GET'])
def get_fib():
    n = request.args.get('number')
    if not n or not n.isdigit(): return "Bad Format", 400
    return str(fib(int(n))), 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=9090)