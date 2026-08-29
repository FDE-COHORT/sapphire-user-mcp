from pydantic import BaseModel


class ServiceLink(BaseModel):
    rel: str
    href: str


class PartnerService(BaseModel):
    serviceId: str
    serviceCode: str
    name: str
    category: str
    serviceType: str
    description: str
    status: str
    labels: dict | None = None
    annotations: dict | None = None
    tags: list[str] | None = None
    links: list[ServiceLink] | None = None


class RecommendationScore(BaseModel):
    relevanceScore: int
    generatedAt: float


class RecommendationSpec(BaseModel):
    recommendation: RecommendationScore
    partnerService: PartnerService


class RecommendationMetadata(BaseModel):
    labels: dict | None = None
    tags: list[str] | None = None
    annotations: dict | None = None


class Recommendation(BaseModel):
    id: str
    createdAt: str
    updatedAt: str
    metadata: RecommendationMetadata | None = None
    spec: RecommendationSpec


class RecommendationsResponse(BaseModel):
    user_email: str
    recommendations: list[Recommendation]
    total_count: int
