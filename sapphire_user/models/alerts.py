from pydantic import BaseModel


class AlertLabels(BaseModel):
    category: str | None = None
    severity: str | None = None


class AlertMetadata(BaseModel):
    deviceId: str | None = None
    alertTimestamp: int | None = None


class Alert(BaseModel):
    id: str
    userId: str
    metricName: str
    metricType: str
    alertMessage: str
    labels: AlertLabels | None = None
    metadata: AlertMetadata | None = None
    annotations: dict | None = None
    links: list | None = None
    tags: list | None = None
    createdAt: str


class AlertsResponse(BaseModel):
    user_email: str
    alerts: list[Alert]
    total_count: int
