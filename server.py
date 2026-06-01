import socket
import threading

HOST = '0.0.0.0'
PORT = 5000

clients = []
clients_lock = threading.Lock()

def broadcast(message: bytes, exclude: socket.socket | None = None) -> None:
    with clients_lock:
        for c in clients.copy():
            if c is exclude:
                continue
            try:
                c.sendall(message)
            except Exception:
                try:
                    c.close()
                except Exception:
                    pass
                if c in clients:
                    clients.remove(c)

def handle_client(conn: socket.socket, addr) -> None:
    try:
        with conn:
            # First message is the user name
            name_data = conn.recv(1024)
            if not name_data:
                return
            name = name_data.decode('utf-8').strip()
            join_msg = f"{name} has joined the chat.\n".encode('utf-8')
            print(join_msg.decode('utf-8').strip())
            with clients_lock:
                clients.append(conn)
            broadcast(join_msg, exclude=conn)

            while True:
                data = conn.recv(4096)
                if not data:
                    break
                broadcast(data, exclude=conn)
    except Exception as e:
        print('Client handler error:', e)
    finally:
        with clients_lock:
            if conn in clients:
                clients.remove(conn)
        try:
            left_msg = f"{name} has left the chat.\n".encode('utf-8')
            print(left_msg.decode('utf-8').strip())
            broadcast(left_msg, exclude=None)
        except Exception:
            pass

def run_server() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as srv:
        srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        srv.bind((HOST, PORT))
        srv.listen()
        print(f"Server listening on {HOST}:{PORT}")
        try:
            while True:
                conn, addr = srv.accept()
                threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()
        except KeyboardInterrupt:
            print('\nServer shutting down')

if __name__ == '__main__':
    run_server()
