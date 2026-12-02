import asyncio
import time
from monitor import StaleDetector

async def feed(drone, detector):
    async for position in drone.telemetry.position():
        detector.update(time.monotonic())



async def check(detector,interval = 1.0):
    was_stale = False
    while True:
        await asyncio.sleep(interval)
        stale = detector.is_stale(time.monotonic())
        if stale != was_stale :
            if stale:
                print("POSITION LOST")
            else:
                print("Position restored")
            was_stale = stale



async def watch_position(drone,timeout_s=3.0, interval =1.0):
    detector = StaleDetector(timeout_s)            
    await asyncio.gather(feed(drone, detector),check(detector,interval))

