from mcp.server.mcpserver import MCPServer
from events.calendar import create_event, delete_event, read_events

mcp = MCPServer("mcp-assistant")

## Google Calendar
mcp.add_tool(create_event)
mcp.add_tool(delete_event)
mcp.add_tool(read_events)

app = mcp.streamable_http_app()

if __name__ == "__main__":
    mcp.run()