import os
import socket
from backend.app import app

def find_free_port(start_port=5000):
    port = int(os.environ.get("PORT", start_port))
    for p in range(port, port + 20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(('127.0.0.1', p)) != 0:
                return p
    return port

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    # If 5000 is already in use by an old app, pick next available
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if s.connect_ex(('127.0.0.1', port)) == 0:
            port = find_free_port(5050)
    print(f"Starting SmartHealth Eats on http://127.0.0.1:{port} ...")
    app.run(host="0.0.0.0", port=port, debug=False)

