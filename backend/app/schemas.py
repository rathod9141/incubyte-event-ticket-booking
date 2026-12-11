from datetime import datetime
from decimal import Decimal
from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator

class RegisterIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class LoginIn(BaseModel):
    email: EmailStr
    password: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_admin: bool
    model_config = ConfigDict(from_attributes=True)

class EventIn(BaseModel):
    event_code: str = Field(min_length=2, max_length=40)
    name: str = Field(min_length=2, max_length=180)
    venue: str = Field(min_length=2, max_length=180)
    category: str = Field(min_length=2, max_length=60)
    starts_at: datetime
    ticket_price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)
    seats_available: int = Field(ge=0)
    description: str = Field(default="", max_length=2000)

    @field_validator("starts_at")
    @classmethod
    def require_timezone(cls, value):
        if value.tzinfo is None:
            raise ValueError("starts_at must include a timezone")
        return value

class EventOut(BaseModel):
    id: int
    event_code: str
    name: str
    venue: str
    category: str
    starts_at: datetime
    ticket_price: Decimal
    seats_available: int
    description: str
    model_config = ConfigDict(from_attributes=True)

class TicketsIn(BaseModel):
    tickets: int = Field(ge=1)

class SeatsIn(BaseModel):
    seats: int = Field(ge=1)

class BookingOut(BaseModel):
    id: int
    user_id: int
    event_id: int
    tickets: int
    total_price: Decimal
    booked_at: datetime
    status: str
    event: EventOut
    model_config = ConfigDict(from_attributes=True)
