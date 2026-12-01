import secrets
from starlette.responses import JSONResponse
from fastmcp.server.auth.providers.github import GitHubProvider
from fastmcp.server.dependencies import get_access_token
from constants import CLIENT_ID, CLIENT_SECRET, GIT_USER, URL, MCP_KEY

if not MCP_KEY:
    raise RuntimeError("MCP_KEY is not set")

GitAuth = GitHubProvider(client_id=CLIENT_ID, client_secret=CLIENT_SECRET, base_url=URL)


def validate_auth():
    token = get_access_token()
    if token is None or token.claims.get("login") != GIT_USER:
        raise PermissionError("Not authorized")


class KeyAuth:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] == "http" and scope["path"].startswith("/mcp"):
            key = dict(scope["headers"]).get(b"mcp-key", b"").decode()
            if not secrets.compare_digest(key, MCP_KEY):
                return await JSONResponse({"error": "Unauthorized"}, status_code=401)(scope, receive, send)

        await self.app(scope, receive, send)
