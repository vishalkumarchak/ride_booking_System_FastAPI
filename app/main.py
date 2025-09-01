from fastapi import FastAPI
from app.api import users, rides, location, fare, admin
from app.core.config import settings
from app.db.session import engine, Base
from dotenv import load_dotenv
from app.api import fare

load_dotenv()

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Ride Booking System", version="1.0")

# Include API routes
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(rides.router, prefix="/rides", tags=["rides"])
app.include_router(location.router, prefix="/location", tags=["location"])
app.include_router(fare.router, prefix="/fare", tags=["fare"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])



@app.get("/")
async def root():
    return {"message": "Welcome to the Ride Booking System API!"}