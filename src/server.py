import asyncio
import sys
import os

# Import hack to allow direct execution
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mcp.server.models import InitializationOptions
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server
import mcp.types as types

try:
    import logic
    from logic import get_theme_parks, get_activities, search_park_by_name, search_activities_by_keyword
except ImportError:
    # Fallback for complex import structures in some environments
    import sys
    sys.path.append(os.path.dirname(os.path.abspath(__file__)))
    from logic import get_theme_parks, get_activities, search_park_by_name, search_activities_by_keyword

server = Server("mcp-tw-theme-park")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="list_theme_parks",
            description="列出台灣所有的觀光遊樂業（主題樂園）及其環境資源資訊（如地址、聯絡電話等）。",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="list_activities",
            description="列出目前台灣主題樂園的活動好康與優惠方案。",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        types.Tool(
            name="search_park",
            description="根據關鍵字搜尋主題樂園資訊。",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {"type": "string", "description": "樂園名稱關鍵字，例如 '六福村'"}
                },
                "required": ["keyword"],
            },
        ),
        types.Tool(
            name="search_activities",
            description="搜尋主題樂園的活動優惠。",
            inputSchema={
                "type": "object",
                "properties": {
                    "keyword": {"type": "string", "description": "活動名稱或內容關鍵字"}
                },
                "required": ["keyword"],
            },
        ),
    ]

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    if name == "list_theme_parks":
        parks = await get_theme_parks()
        return [types.TextContent(type="text", text=str(parks))]
    
    elif name == "list_activities":
        activities = await get_activities()
        return [types.TextContent(type="text", text=str(activities))]
    
    elif name == "search_park":
        keyword = arguments.get("keyword", "")
        results = await search_park_by_name(keyword)
        return [types.TextContent(type="text", text=str(results))]
    
    elif name == "search_activities":
        keyword = arguments.get("keyword", "")
        results = await search_activities_by_keyword(keyword)
        return [types.TextContent(type="text", text=str(results))]
    
    else:
        raise ValueError(f"Unknown tool: {name}")

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="mcp-tw-theme-park",
                server_version="0.1.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"Server startup error: {e}", file=sys.stderr)
        sys.exit(1)
