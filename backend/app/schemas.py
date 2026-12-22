from datetime import date, datetime
from decimal import Decimal
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

BillingCycle = Literal["weekly", "monthly", "quarterly", "yearly"]
SubscriptionStatus = Literal["active", "paused", "cancelled"]


class UserCreate(BaseModel):
    email: EmailStr
    timezone: str = "America/Chicago"


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    timezone: str
    created_at: datetime


class SubscriptionBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    amount: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    currency: str = Field(default="USD", min_length=3, max_length=3)
    billing_cycle: BillingCycle
    next_billing_date: date
    category: Optional[str] = Field(default=None, max_length=50)
    status: SubscriptionStatus = "active"


class SubscriptionCreate(SubscriptionBase):
    user_id: int


class SubscriptionUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    amount: Optional[Decimal] = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    currency: Optional[str] = Field(default=None, min_length=3, max_length=3)
    billing_cycle: Optional[BillingCycle] = None
    next_billing_date: Optional[date] = None
    category: Optional[str] = Field(default=None, max_length=50)
    status: Optional[SubscriptionStatus] = None


class SubscriptionOut(SubscriptionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    created_at: datetime