from pydantic import BaseModel


class ServiceSpec(BaseModel):
    serviceCode: str
    name: str
    category: str
    serviceType: str
    description: str


class ServiceLink(BaseModel):
    rel: str
    href: str


class ServiceMetadata(BaseModel):
    labels: dict | None = None
    annotations: dict | None = None
    tags: list[str] | None = None
    links: list[ServiceLink] | None = None


class ServicePricing(BaseModel):
    id: str
    pricingModel: str
    currency: str
    amount: float
    billingCycle: str


class ServiceAvailability(BaseModel):
    id: str
    country: str
    city: str | None = None
    platform: str


class ServiceSla(BaseModel):
    uptime: str | None = None
    responseTime: str | None = None


class ServiceContract(BaseModel):
    id: str
    contractStart: str
    contractEnd: str
    revenueShare: float
    sla: ServiceSla | None = None
    status: str


class PartnerService(BaseModel):
    id: str
    partnerId: str
    status: str
    spec: ServiceSpec
    metadata: ServiceMetadata | None = None
    pricing: list[ServicePricing] | None = None
    availability: list[ServiceAvailability] | None = None
    contract: ServiceContract | None = None
    createdAt: str
    updatedAt: str
