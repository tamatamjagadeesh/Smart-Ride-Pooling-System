from pydantic import BaseModel, EmailStr
from datetime import date, time

# ---------- USER ----------

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ---------- RIDE ----------

from pydantic import BaseModel
from datetime import date, time

class RideRequestCreate(BaseModel):
    user_id: int
    pickup: str
    drop: str
    ride_date: date
    ride_time: time



class RideRequestResponse(BaseModel):
    id: int
    pickup: str
    drop: str
    ride_date: date
    ride_time: time
    user_id: int

    class Config:
        from_attributes = True

from pydantic import BaseModel

class RideAcceptRequest(BaseModel):
    match_id: int
    ride_id: int
    accepted: bool




class RideAcceptConfirm(BaseModel):
    acceptance_id: int
    user_role: str   # "base" or "matched"

class RideMatchCreate(BaseModel):
    ride_a_id: int
    ride_b_id: int

