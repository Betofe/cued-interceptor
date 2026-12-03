import asyncio
from position_watch import watch_position


class FakeTelemetry:
    async def position(self):
        # First three position readings
        for _ in range(3):
            yield object()
            await asyncio.sleep(0.1)

        # Silence: no position readings for 0.8 seconds
        await asyncio.sleep(0.8)

        # Three more position readings (recovery)
        for _ in range(3):
            yield object()
            await asyncio.sleep(0.1)

        # Keep running until the test timeout stops the watcher
        await asyncio.sleep(10)


class FakeDrone:
    def __init__(self):
        self.telemetry = FakeTelemetry()


def test_position_loss_and_recovery(capsys):
    drone = FakeDrone()

    async def run():
        try:
            await asyncio.wait_for(
                watch_position(
                    drone,
                    timeout_s=0.3,
                    interval=0.1
                ),
                timeout=2.0
            )
        except asyncio.TimeoutError:
            pass

    asyncio.run(run())

    output = capsys.readouterr().out

    assert "POSITION LOST" in output
    assert "Position restored" in output

    assert output.index("POSITION LOST") < output.index("Position restored")

