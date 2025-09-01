from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.db import models, schemas
from app.db.session import get_db
from app.services.ride_service import RideService
from typing import List

router = APIRouter()

from app.dependencies import get_current_user

@router.post("/book", response_model=schemas.RideResponse)
def book_ride(ride_request: schemas.RideRequest, db: Session = Depends(get_db)):
    ride_service = RideService(db)
    ride = ride_service.book_ride(ride_request)
    if not ride:
        raise HTTPException(status_code=400, detail="Ride booking failed")
    return ride


@router.get("/rides/{ride_id}", response_model=schemas.RideResponse)
def get_ride(ride_id: int, db: Session = Depends(get_db)):
    ride_service = RideService(db)
    ride = ride_service.get_ride(ride_id)
    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    return {
        "id": ride.id,
        "user_id": ride.user_id,
        "pickup_location": ride.start_location,
        "dropoff_location": ride.end_location,
        "ride_time": ride.created_at,
        "fare_estimate": ride.fare,
        "status": ride.status,
    }

@router.get("/user/{user_id}", response_model=list[schemas.RideResponse])
def get_user_rides(user_id: int, db: Session = Depends(get_db)):
    ride_service = RideService(db)
    rides = ride_service.get_user_rides(user_id)
    return rides

@router.get("/rides/history/{user_id}", response_model=List[schemas.RideResponse])
def get_ride_history(user_id: int, db: Session = Depends(get_db)):
    ride_service = RideService(db)
    history = ride_service.get_ride_history(user_id)
    return history
