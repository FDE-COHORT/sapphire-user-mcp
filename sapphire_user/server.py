from mcp.server.fastmcp import FastMCP

from sapphire_user.config import settings
from sapphire_user.tools import (
    alerts,
    recommendations,
    subscriptions,
)


mcp = FastMCP("Sapphire User MCP", host=settings.host, port=settings.port)

# Register all tools at module load time.
alerts.register(mcp)
recommendations.register(mcp)
subscriptions.register(mcp)


def main() -> None:
    mcp.run(transport="sse")


if __name__ == "__main__":
    main()
