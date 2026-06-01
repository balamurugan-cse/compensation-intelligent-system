# Real-Time Chat Application (Python)

Simple multi-client text chat implemented with Python sockets and threads.

Requirements
- Python 3.8+

Run the server

```bash
python server.py
```

Run a client (open multiple terminals)

```bash
python client.py
```

Usage
- When a client starts it prompts for a name, then you can type messages to broadcast.
- Type `/quit` or Ctrl+C to exit a client.

Notes
- Server listens on port 5000 by default. Edit `HOST`/`PORT` in the files if needed.
- This project is intentionally minimal; it is suitable as a learning example.

Web (browser) client

- A simple web UI is available under the `web/` folder: serve it with Python's static HTTP server and run the WebSocket relay:

```bash
# from the project root: install websocket support
pip install websockets

# serve the static files (opens on port 8000)
cd web
python -m http.server 8000

# in another terminal run the websocket relay (port 6789)
python ../websocket_server.py
```

Then open http://localhost:8000 in your browser; the page will connect to the WebSocket relay on port 6789.
