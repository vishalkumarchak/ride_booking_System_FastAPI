from fastapi import APIRouter
from app.db.schemas import LocationBase

router = APIRouter()

@router.post("/", response_model=LocationBase)
async def create_location(location: LocationBase):
    return location

@router.get("/{location_id}", response_model=LocationBase)
async def get_location(location_id: int):
    return {"location_id": location_id}
