from sqlalchemy.orm import Session
from repositories.bus_repository import BusRepository
from repositories.travel_repository import TravelRepository
from fastapi import HTTPException
from schemas.all_schemas import BusCreate

class BusService:
    def __init__(self, db: Session):
        self.bus_repo = BusRepository(db)
        self.travel_repo = TravelRepository(db)

    def create_bus(self, bus_data: BusCreate):
        # RF12: Placa única
        if self.bus_repo.get_by_plate(bus_data.plate):
            raise HTTPException(status_code=400, detail="Esta placa já está cadastrada.")
        return self.bus_repo.create(bus_data.dict())

    def check_bus_availability(self, bus_id: int, date_time):
        # RF13: Impedir ônibus em duas viagens no mesmo horário
        conflict = self.travel_repo.check_bus_availability(bus_id, date_time)
        if conflict:
            raise HTTPException(status_code=400, detail="O ônibus já possui uma viagem agendada para este horário.")
        return True