import asyncio
import sys

from mcp import Client, StdioServerParameters

SERVER = StdioServerParameters(command=sys.executable, args=["server.py"])


async def main():
    async with Client(SERVER) as client:
        print("giao thức:", client.protocol_version)
        print("server:", client.server_info.name, client.server_info.version)
        for tool in (await client.list_tools()).tools:
            print("công cụ:", tool.name, tool.input_schema["properties"], "bắt buộc:", tool.input_schema.get("required"))
        ok = await client.call_tool("get_order_status", {"order_id": "A100"})
        print("A100:", ok.content[0].text, ok.is_error)
        bad = await client.call_tool("get_order_status", {"order_id": "Z9"})
        print("Z9:", bad.content[0].text, bad.is_error)
        resource = await client.read_resource("shop://policy")
        print("resource:", resource.contents[0].text)


if __name__ == "__main__":
    asyncio.run(main())
