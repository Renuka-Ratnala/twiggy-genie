from pydantic import BaseModel, Field


class OrderPreviewResponse(BaseModel):
    confirmation_id: str
    items: list[dict]
    total_amount: float
    expires_in_seconds: int
    requires_additional_confirmation: bool


class PlaceOrderRequest(BaseModel):
    confirmation_id: str
    high_value_confirmed: bool = False


class OrderResponse(BaseModel):
    id: str
    total_amount: float
    status: str

class OrderTrackingResponse(BaseModel):
    id: str
    status: str
    total_amount: float


class OrderStatusUpdate(BaseModel):
    status: str