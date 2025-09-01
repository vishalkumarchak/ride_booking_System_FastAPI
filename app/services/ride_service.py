from sqlalchemy.orm import Session
from app.db import models, schemas
from app.db.models import Ride
from datetime import datetime

class RideService:
    def __init__(self, db: Session):
        self.db = db

    def book_ride(self, ride_request):
        ride = Ride(
            user_id=ride_request.user_id,
            start_location=ride_request.pickup_location,   
            end_location=ride_request.dropoff_location,   
            fare=100.0,                                  
            status="pending",
            created_at=datetime.utcnow()
        )
        self.db.add(ride)
        self.db.commit()
        self.db.refresh(ride)

        # Return mapped response
        return {
            "id": ride.id,
            "user_id": ride.user_id,
            "pickup_location": ride.start_location,
            "dropoff_location": ride.end_location,
            "ride_time": ride_request.ride_time,
            "fare_estimate": ride.fare,
            "status": ride.status
        }
    
    def get_ride(self, ride_id: int):  
        return self.db.query(models.Ride).filter(models.Ride.id == ride_id).first()
    
    def get_user_rides(self, user_id: int):
        rides = self.db.query(models.Ride).filter(models.Ride.user_id == user_id).all()
        return [
         {
             "id": ride.id,
             "user_id": ride.user_id,
             "pickup_location": ride.start_location,  
             "dropoff_location": ride.end_location,   
             "ride_time": ride.created_at,
             "fare_estimate": ride.fare,                
             "status": ride.status
          }
         for ride in rides
       ]

    def get_ride_history(self, user_id: int):
        """Fetch all rides for a given user"""
        history = self.db.query(Ride).filter(Ride.user_id == user_id).all()
        return [
            {
                "id": ride.id,
                "user_id": ride.user_id,
                "pickup_location": ride.start_location,
                "dropoff_location": ride.end_location,
                "ride_time": ride.created_at,
                "fare_estimate": ride.fare,
                "status": ride.status
            }
            for ride in history
        ]