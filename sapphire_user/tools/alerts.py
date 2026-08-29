import httpx
from mcp.server.fastmcp import FastMCP

from sapphire_user.config import settings
from sapphire_user.models.alerts import Alert, AlertsResponse


def register(mcp: FastMCP) -> None:
    @mcp.tool()
    async def get_user_alerts(user_email: str) -> AlertsResponse:
        """
        Get health alerts for a user.

        Retrieves alerts triggered by health metric thresholds (e.g. low activity,
        abnormal vitals). Returns all alerts with severity, category, and message.

        Args:
            user_email: The user's email address (e.g. sarah.chen@sapphirewellness.com).
        """
        url = f"{settings.user_profile_api_base_url}/api/v1/users/alerts"
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params={"userEmail": user_email})
            response.raise_for_status()
            data = response.json()
        return AlertsResponse(
            user_email=user_email,
            alerts=[Alert(**item) for item in data],
            total_count=len(data),
        )
