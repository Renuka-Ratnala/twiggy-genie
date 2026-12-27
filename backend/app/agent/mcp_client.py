import httpx

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

from app.mcp_server.auth import TwiggyTokenVerifier


MCP_URL = "http://127.0.0.1:8001/mcp"


async def call_mcp_tool(token: str, tool_name: str, arguments: dict):
    async with httpx.AsyncClient(
        headers={
            "Authorization": f"Bearer {token}"
        },
        timeout=30
    ) as http_client:

        async with streamable_http_client(
            MCP_URL,
            http_client=http_client
        ) as (read_stream, write_stream):

            async with ClientSession(
                read_stream,
                write_stream
            ) as session:

                await session.initialize()

                result = await session.call_tool(
                    tool_name,
                    arguments=arguments
                )

                return {
                    "is_error": result.is_error,
                    "content": [
                        item.text
                        for item in result.content
                        if hasattr(item, "text")
                    ]
                }