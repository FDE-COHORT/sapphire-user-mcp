from pydantic import BaseModel

from sapphire_user.models.partner_service import PartnerService


class AssociationContext(BaseModel):
    endDate: str | None = None


class Subscription(BaseModel):
    id: str
    userId: str
    partnerServiceId: str
    associationContext: AssociationContext | None = None
    isActive: bool
    createdAt: str
    updatedAt: str
    service_details: PartnerService | None = None


class SubscriptionsResponse(BaseModel):
    user_email: str
    subscriptions: list[Subscription]
    total_count: int
