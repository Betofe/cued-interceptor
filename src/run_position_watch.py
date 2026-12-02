import asyncio
from connect import connect
from mavsdk import System
from position_watch import watch_position

async def main():
    drone = await connect()
    await watch_position(drone)


    async for state in drone.core.connection_state():
        if state.is_connected:
            print("Drone discovered")
            break

    async for _ in drone.telemetry.position():
        print("Receiving position data. Watching now.")
        break

    await watch_position(drone)

asyncio.run(main())
