from http.client import HTTPException

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import role_required
from models.entities import UserRole
from repositories.bus_repository import BusRepository
from schemas.all_schemas import BusCreate, BusUpdate
from services.bus_service import BusService

router = APIRouter(prefix="/buses", tags=["Ônibus"])

@router.post("/", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def create_bus(bus_in: BusCreate, db: Session = Depends(get_db)):
    return BusService(db).create_bus(bus_in)

@router.get("/")
def list_buses(db: Session = Depends(get_db)):
    return BusService(db).bus_repo.get_all()


@router.get("/{bus_id}")
def get_bus(bus_id: int, db: Session = Depends(get_db)):
    repo = BusRepository(db)
    bus = repo.get_by_id(bus_id)
    if not bus:
        raise HTTPException(status_code=404, detail="Ônibus não encontrado")
    return bus


@router.put("/{bus_id}", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def update_bus(bus_id: int, bus_in: BusUpdate, db: Session = Depends(get_db)):
    repo = BusRepository(db)
    bus = repo.get_by_id(bus_id)
    if not bus:
        raise HTTPException(status_code=404, detail="Ônibus não encontrado")

    # Atualiza apenas os campos enviados
    update_data = bus_in.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(bus, key, value)

    db.commit()
    db.refresh(bus)
    return bus


@router.delete("/{bus_id}", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def delete_bus(bus_id: int, db: Session = Depends(get_db)):
    repo = BusRepository(db)
    success = repo.delete(bus_id)
    if not success:
        raise HTTPException(status_code=404, detail="Ônibus não encontrado")
    return {"message": "Ônibus removido com sucesso"}