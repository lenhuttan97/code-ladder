import asyncio
import sys

from mcp import Client, StdioServerParameters

sys.tracebacklimit = 0


async def main():
    async with Client(StdioServerParameters(command=sys.executable, args=["loan_server.py"])) as client:
        await client.list_tools()


asyncio.run(main())
