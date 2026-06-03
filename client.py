
import socket
import threading
import sys

HOST = '127.0.0.1'
PORT = 5000

def receive_loop(sock: socket.socket) -> None:
    try:
        while True:
            data = sock.recv(4096)
            if not data:
                print('\nDisconnected from server')
                break
            print(data.decode('utf-8'), end='')
    except Exception as e:
        print('\nReceive error:', e)
    finally:
        try:
            sock.close()
        except Exception:
            pass

def main() -> None:
    name = input('Enter your name: ').strip() or 'Anonymous'
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
        except Exception as e:
            print('Unable to connect to server:', e)
            return

        # Send name as initial handshake
        s.sendall((name + '\n').encode('utf-8'))

        threading.Thread(target=receive_loop, args=(s,), daemon=True).start()

        try:
            while True:
                msg = input()
                if msg.strip() == '/quit':
                    print('Quitting')
                    break
                s.sendall((f"{name}: {msg}\n").encode('utf-8'))
        except KeyboardInterrupt:
            pass

if __name__ == '__main__':
    main()
