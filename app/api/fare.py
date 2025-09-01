from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.db.schemas import FareEstimateRequest, FareEstimateResponse
from app.services.fare_service import FareService

router = APIRouter()


@router.post("/estimate-fare", response_model=FareEstimateResponse)
def estimate_fare(request: FareEstimateRequest):
    fare_service = FareService()
    estimated_fare = fare_service.estimate_fare(request)

    return FareEstimateResponse(estimated_fare=estimated_fare)



# @router.post("/estimate")
# def estimate_fare(request: FareEstimateRequest):
#     return fare_service.get_fare_details(
#         distance=request.distance,
#         duration=request.duration
#     )

# @router.post("/process-payment")
# async def process_payment(request: PaymentRequest):
#     # Here you would integrate with a payment processing service
#     # For now, we will just simulate a successful payment
#     if request.amount <= 0:
#         raise HTTPException(status_code=400, detail="Invalid payment amount")
#     return {"message": "Payment processed successfully"}