from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/subscriptions", tags=["subscriptions"])


def get_subscription_or_404(db: Session, subscription_id: int) -> models.Subscription:
    subscription = db.get(models.Subscription, subscription_id)
    if subscription is None:
        raise HTTPException(status_code=404, detail="Subscription not found")
    return subscription


@router.post("", response_model=schemas.SubscriptionOut, status_code=status.HTTP_201_CREATED)
def create_subscription(payload: schemas.SubscriptionCreate, db: Session = Depends(get_db)):
    if db.get(models.User, payload.user_id) is None:
        raise HTTPException(status_code=404, detail="User not found")

    subscription = models.Subscription(**payload.model_dump())
    db.add(subscription)
    db.commit()
    db.refresh(subscription)
    return subscription


@router.get("", response_model=List[schemas.SubscriptionOut])
def list_subscriptions(user_id: int, db: Session = Depends(get_db)):
    return (
        db.query(models.Subscription)
        .filter(models.Subscription.user_id == user_id)
        .order_by(models.Subscription.next_billing_date)
        .all()
    )


@router.get("/{subscription_id}", response_model=schemas.SubscriptionOut)
def get_subscription(subscription_id: int, db: Session = Depends(get_db)):
    return get_subscription_or_404(db, subscription_id)


@router.patch("/{subscription_id}", response_model=schemas.SubscriptionOut)
def update_subscription(
    subscription_id: int,
    payload: schemas.SubscriptionUpdate,
    db: Session = Depends(get_db),
):
    subscription = get_subscription_or_404(db, subscription_id)
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(subscription, field, value)
    db.commit()
    db.refresh(subscription)
    return subscription


@router.delete("/{subscription_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_subscription(subscription_id: int, db: Session = Depends(get_db)):
    subscription = get_subscription_or_404(db, subscription_id)
    db.delete(subscription)
    db.commit()