# /// script
# dependencies = ["pygame-ce"]
# ///

import asyncio

from scripts.startgame import StartGame


async def main():
    game = StartGame()
    await game.run()


if __name__ == "__main__":
    asyncio.run(main())
