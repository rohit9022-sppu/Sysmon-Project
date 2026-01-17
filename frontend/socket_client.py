import socket
import json

SOCKET_PATH = "/tmp/sysmon.sock"

def send_command(cmd):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(SOCKET_PATH)
    s.sendall(cmd.encode())

    data = s.recv(1024).decode()
    s.close()
    return data

def fetch_data():
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.connect(SOCKET_PATH)
    s.sendall(b"GET_PROCESSES\n")

    data = b""
    while True:
        chunk = s.recv(4096)
        if not chunk:
            break
        data += chunk

    s.close()
    return json.loads(data.decode())

