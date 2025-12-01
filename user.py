import asyncio
import websockets
import sys
import json

async def cere_date(sensor_ids):
    uri = "ws://localhost:8765"
    async with websockets.connect(uri) as websocket:
        for sensor_id in sensor_ids:
            print(f"Am solicitat date pentru senzorul {sensor_id}")
            await websocket.send(str(sensor_id))

            for _ in range(3):
                raspuns = await websocket.recv()
                data = json.loads(raspuns)
                print(f"Senzor ID: {data['id']}, Timp: {data['timestamp']}, Temperatura: {data['temperature']} °C")
            await asyncio.sleep(0.2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Exemplu de rulare: python3 user.py 1 4 2")
        sys.exit(1)
    sensor_ids = sys.argv[1:]
    asyncio.run(cere_date(sensor_ids))
