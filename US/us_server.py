from flask import Flask, request
import requests, socket

app = Flask(__name__)

@app.route('/fibonacci')
def main():
    h = request.args.get('hostname')
    fs_p = request.args.get('fs_port')
    n = request.args.get('number')
    as_ip = request.args.get('as_ip')
    as_p = int(request.args.get('as_port'))

    if not all([h, fs_p, n, as_ip, as_p]): return "Missing Params", 400

    # Step 1: DNS Query
    query = f"TYPE=A\nNAME={h}"
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(5)
    sock.sendto(query.encode(), (as_ip, as_p))
    
    data, _ = sock.recvfrom(1024)
    fs_ip = data.decode().split('VALUE=')[1].split()[0]
    
    # Step 2: Get Fibonacci
    res = requests.get(f"http://{fs_ip}:{fs_p}/fibonacci?number={n}")
    return res.text, 200

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)