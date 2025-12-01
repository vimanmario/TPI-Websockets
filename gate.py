import asyncio
import websockets
import json
from datetime import datetime
import random

async def trimite_date_senzor(websocket, sensor_id):
    for _ in range(3):
        temperatura = round(random.uniform(-20, 40), 2)
        mesaj = {
            "id": sensor_id,
            "timestamp": datetime.now().isoformat(),
            "temperature": temperatura
        }
        await websocket.send(json.dumps(mesaj))
        print(f"[INFO] Mesaj trimis pentru senzor {sensor_id}: {mesaj}")
        await asyncio.sleep(random.uniform(0.2, 0.5))

async def handler(websocket):
    try:
        async for mesaj in websocket:
            sensor_id = mesaj.strip()
            print(f"[INFO] Cerere primită pentru senzor ID: {sensor_id}")
            await trimite_date_senzor(websocket, sensor_id)
    except websockets.exceptions.ConnectionClosedOK:
        print("[INFO] Conexiune închisă corect")
    except Exception as e:
        print(f"[ERROR] {e}")

async def main():
    server = await websockets.serve(handler, "localhost", 8765)
    print("[INFO] Gate pornit, ascultă pe ws://localhost:8765")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())
