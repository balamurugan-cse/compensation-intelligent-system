import asyncio
import websockets

PORT = 6789
clients = set()

async def handler(ws):
    # newer `websockets` versions call the handler with a single WebSocket
    clients.add(ws)
    try:
        async for message in ws:
            # relay to all other clients
            await asyncio.gather(*[c.send(message) for c in clients if c is not ws])
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        clients.remove(ws)

async def main():
    async with websockets.serve(handler, '0.0.0.0', PORT):
        print(f'WebSocket server listening on 0.0.0.0:{PORT}')
        await asyncio.Future()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('\nWebSocket server shutting down')
