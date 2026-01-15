from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime
from models.entities import UserRole, TravelStatus, AttendanceStatus

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: str
    role: UserRole

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None
    role: UserRole
    class Config: from_attributes = True

class BusCreate(BaseModel):
    plate: str
    capacity: int

class BusUpdate(BaseModel):
    plate: Optional[str] = None
    capacity: Optional[int] = None

class RouteCreate(BaseModel):
    origin: str
    destination: str

class TravelCreate(BaseModel):
    date_time: datetime
    bus_id: int
    route_id: int

class AttendanceUpdate(BaseModel):
    status: AttendanceStatus

class Token(BaseModel):
    access_token: str
    token_type: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    role: Optional[UserRole] = None
    is_active: Optional[bool] = None
    password: Optional[str] = None

class RouteUpdate(BaseModel):
    origin: Optional[str] = None
    destination: Optional[str] = None
    is_active: Optional[bool] = None