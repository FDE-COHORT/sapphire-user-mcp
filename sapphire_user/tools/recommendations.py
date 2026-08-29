import httpx
from mcp.server.fastmcp import FastMCP

from sapphire_user.config import settings
from sapphire_user.models.recommendations import Recommendation, RecommendationsResponse


def register(mcp: FastMCP) -> None:
    @mcp.tool()
    async def get_user_recommendations(user_email: str) -> RecommendationsResponse:
        """
        Get wellness service recommendations for a user.

        Returns personalised partner service recommendations (fitness, nutrition,
        health screenings, etc.) ranked by relevance score based on the user's
        health profile.

        Args:
            user_email: The user's email address (e.g. margaret.thompson@sapphirewellness.com).
        """
        url = f"{settings.user_profile_api_base_url}/api/v1/users/recommendations"
        async with httpx.AsyncClient() as client:
            response = await client.get(url, params={"userEmail": user_email})
            response.raise_for_status()
            data = response.json()
        return RecommendationsResponse(
            user_email=user_email,
            recommendations=[Recommendation(**item) for item in data],
            total_count=len(data),
        )
