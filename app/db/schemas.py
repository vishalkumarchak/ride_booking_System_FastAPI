from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from datetime import datetime

class UserBase(BaseModel):
    email: str
    full_name: str

class UserCreate(UserBase):
    username: str
    email: EmailStr
    full_name: str
    phone_number: str
    password: str   
    is_active: bool = True
    is_admin: bool = False

class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    full_name: str
    phone_number: str
    is_active: bool
    is_admin: bool

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class User(UserBase):
    id: int
    is_active: bool
    is_admin: bool

    class Config:
        from_attributes = True

class RideBase(BaseModel):
    user_id: int
    pickup_location: str
    dropoff_location: str
    ride_time: datetime

class RideCreate(RideBase):
    pass

class Ride(RideBase):
    id: int
    fare_estimate: float
    status: str

    class Config:
        from_attributes = True

class RideUpdate(BaseModel):
    start_location: Optional[str] = None
    end_location: Optional[str] = None
    fare: Optional[float] = None
    status: Optional[str] = None


class RideRequest(BaseModel):
    user_id: int
    pickup_location: str
    dropoff_location: str
    ride_time: datetime

class RideResponse(BaseModel):
    id: int
    user_id: int
    pickup_location: str
    dropoff_location: str
    ride_time: datetime
    fare_estimate: float
    status: str

    class Config:
        from_attributes = True   

class FareEstimate(BaseModel):
    ride_id: int
    estimated_fare: float

class AdminUser(BaseModel):
    id: int
    email: str
    full_name: str
    is_active: bool
    is_admin: bool

    class Config:
        from_attributes = True

class AdminRide(BaseModel):
    id: int
    user_id: int
    pickup_location: str
    dropoff_location: str
    fare_estimate: float
    status: str

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone_number: Optional[str] = None
    password: Optional[str] = None

class RideEstimate(BaseModel):
    pickup_location: str
    dropoff_location: str
    ride_time: datetime


class FareEstimateRequest(BaseModel):
    pickup_location: str
    dropoff_location: str
    ride_time: datetime
    distance: float | None = None
    duration: float | None = None


class FareEstimateResponse(BaseModel):
    estimated_fare: float

class Driver(BaseModel):
    id: int
    name: str
    email: str
    phone_number: str
    is_active: bool

    class Config:
        from_attributes = True

class PaymentRequest(BaseModel):
    user_id: int
    amount: float
    payment_method: str


class LocationBase(BaseModel):
    user_id: int
    latitude: float
    longitude: float

class LocationCreate(LocationBase):
    pass

class Location(LocationBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True


# ✅ For creating user
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

# ✅ For updating user
class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

# ✅ For response
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True
