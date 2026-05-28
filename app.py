import os
import asyncio
import websockets

async def handle_connection(websocket, path):
    print(f"New client connected from: {websocket.remote_address}")
    try:
        async for message in websocket:
            print(f"Received data: {message}")
            # Echoes the received data back to your local listener/tool
            await websocket.send(f"Server received: {message}")
    except websockets.exceptions.ConnectionClosed:
        print("Client disconnected.")

async def main():
    # Render assigns a random port dynamically via environment variables
    # If PORT isn't found, it falls back to 4444 for local testing
    port = int(os.environ.get("PORT", 4444))
    
    print(f"Starting persistent background server on port: {port}")
    async with websockets.serve(handle_connection, "0.0.0.0", port):
        await asyncio.Future() # Keeps the script running 24/7 forever

if __name__ == "__main__":
    asyncio.run(main())
