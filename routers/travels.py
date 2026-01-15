from fastapi import APIRouter, Depends, Body
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import role_required
from models.entities import UserRole, TravelStatus
from schemas.all_schemas import TravelCreate
from services.travel_service import TravelService

router = APIRouter(prefix="/travels", tags=["Viagens"])

@router.get("/")
def list_travels(db: Session = Depends(get_db)):
    return TravelService(db).repository.get_all()

@router.post("/", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def create_travel(travel_in: TravelCreate, db: Session = Depends(get_db)):
    return TravelService(db).create_travel(travel_in)

@router.patch("/{travel_id}/status", dependencies=[Depends(role_required([UserRole.ADMIN, UserRole.RESPONSIBLE]))])
def update_travel_status(travel_id: int, status: TravelStatus = Body(...), db: Session = Depends(get_db)):
    return TravelService(db).update_status(travel_id, status)