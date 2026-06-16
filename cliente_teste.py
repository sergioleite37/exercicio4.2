import asyncio
import json
import logging
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

logging.disable(logging.CRITICAL)


async def main() -> dict:
    params = StdioServerParameters(command="python", args=["servidor_mcp.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            def parse_single(result):
                c = result.content[0]
                return json.loads(c.text) if hasattr(c, "text") else c

            def parse_list(result):
                # FastMCP serializes each list item as a separate TextContent block
                items = [json.loads(c.text) for c in result.content if hasattr(c, "text")]
                if len(items) == 1 and isinstance(items[0], list):
                    return items[0]
                return items

            return {
                "tools": nomes,
                "criar_resultado": parse_single(criar),
                "listar_resultado": parse_list(listar),
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main())))
