from typing import Dict, Any
from geopy.distance import geodesic
from app.db.schemas import FareEstimateRequest, FareEstimateResponse

class FareService:
    def __init__(self, base_fare: float = 50, cost_per_km: float = 10, cost_per_minute: float = 2):
        self.base_fare = base_fare
        self.cost_per_km = cost_per_km
        self.cost_per_minute = cost_per_minute

    def estimate_fare(self, request: FareEstimateRequest) -> float:
        # If distance/duration not provided, calculate dummy distance
        distance = request.distance or self._calculate_distance(
            request.pickup_location, request.dropoff_location
        )
        duration = request.duration or 20.0  # assume 20 mins default

        return self.base_fare + (self.cost_per_km * distance) + (self.cost_per_minute * duration)

    def _calculate_distance(self, start: str, end: str) -> float:
        return 10.0  # dummy fixed distance


    def get_fare_details(self, distance: float, duration: float) -> Dict[str, Any]:
        estimated_fare = self.estimate_fare(distance, duration)
        return {
            "base_fare": self.base_fare,
            "cost_per_km": self.cost_per_km,
            "cost_per_minute": self.cost_per_minute,
            "estimated_fare": estimated_fare,
            "distance": distance,
            "duration": duration
        }

fare_service = FareService(base_fare=30, cost_per_km=5, cost_per_minute=2)