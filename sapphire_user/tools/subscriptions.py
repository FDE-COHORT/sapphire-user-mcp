import asyncio

import httpx
from mcp.server.fastmcp import FastMCP

from sapphire_user.config import settings
from sapphire_user.models.partner_service import PartnerService
from sapphire_user.models.subscriptions import Subscription, SubscriptionsResponse


async def _fetch_service_details(
    client: httpx.AsyncClient, service_id: str
) -> dict | None:
    """Fetch partner service details by ID, returning None on any error."""
    url = (
        f"{settings.partner_service_api_base_url}"
        f"/sapphire-wellness-partner-service/partner-services/services/{service_id}"
    )
    try:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()
    except Exception:
        return None


def register(mcp: FastMCP) -> None:
    @mcp.tool()
    async def get_user_subscriptions(user_email: str) -> SubscriptionsResponse:
        """
        Get active service subscriptions for a user, including full service details.

        Fetches the partner services the user has enrolled in, then enriches each
        subscription with the complete service specification, pricing, availability,
        and contract information from the partner service catalogue.

        Args:
            user_email: The user's email address (e.g. elena.rodriguez@sapphirewellness.com).
        """
        subs_url = f"{settings.user_profile_api_base_url}/api/v1/users/{user_email}/subscriptions"

        async with httpx.AsyncClient() as client:
            # Step 1: fetch subscriptions
            subs_response = await client.get(subs_url)
            subs_response.raise_for_status()
            subs_data = subs_response.json()

            # Step 2: concurrently fetch service details for every subscription
            service_details_list = await asyncio.gather(
                *[
                    _fetch_service_details(client, item["partnerServiceId"])
                    for item in subs_data
                ]
            )

        subscriptions = [
            Subscription(
                **item,
                service_details=PartnerService(**svc) if svc else None,
            )
            for item, svc in zip(subs_data, service_details_list)
        ]

        return SubscriptionsResponse(
            user_email=user_email,
            subscriptions=subscriptions,
            total_count=len(subscriptions),
        )
