from fastapi import HTTPException
from typing import List, Dict
from app.db.models import UserLocation
from app.db.session import get_db
from sqlalchemy.orm import Session

class LocationService:
    def __init__(self, db: Session):
        self.db = db

    def update_user_location(self, user_id: int, latitude: float, longitude: float) -> UserLocation:
        location = self.db.query(UserLocation).filter(UserLocation.user_id == user_id).first()
        if location:
            location.latitude = latitude
            location.longitude = longitude
            self.db.commit()
            self.db.refresh(location)
            return location
        else:
            raise HTTPException(status_code=404, detail="User location not found")

    def get_user_location(self, user_id: int) -> UserLocation:
        location = self.db.query(UserLocation).filter(UserLocation.user_id == user_id).first()
        if location:
            return location
        else:
            raise HTTPException(status_code=404, detail="User location not found")

    def get_all_user_locations(self) -> List[Dict]:
        locations = self.db.query(UserLocation).all()
        return [{"user_id": loc.user_id, "latitude": loc.latitude, "longitude": loc.longitude} for loc in locations]