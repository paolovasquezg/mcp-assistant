from fastmcp import FastMCP
from starlette.middleware import Middleware
from events.calendar import create_event, delete_event, read_events
from security import GitAuth, KeyAuth

mcp = FastMCP("mcp-assistant", auth=GitAuth)

# Google Calendar
mcp.add_tool(create_event)
mcp.add_tool(delete_event)
mcp.add_tool(read_events)

app = mcp.http_app(middleware=[Middleware(KeyAuth)])

if __name__ == "__main__":
    mcp.run()
