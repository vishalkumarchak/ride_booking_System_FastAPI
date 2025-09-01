from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db import models

# Placeholder: Replace with JWT/token authentication later
def get_current_user(db: Session = Depends(get_db)) -> models.User:
    user = db.query(models.User).first()  # ⚠️ just fetches first user for now
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
        )
    return user
