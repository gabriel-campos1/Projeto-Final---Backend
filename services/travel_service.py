from sqlalchemy.orm import Session
from repositories.travel_repository import TravelRepository
from services.bus_service import BusService
from services.route_service import RouteService
from models.entities import TravelStatus
from fastapi import HTTPException


class TravelService:
    def __init__(self, db: Session):
        self.db = db
        self.repository = TravelRepository(db)
        self.bus_service = BusService(db)
        self.route_service = RouteService(db)

    def create_travel(self, travel_data):
        # RF20: Vínculo obrigatório validado pelo schema
        # RF17: Validar se a rota está ativa
        self.route_service.get_active_route(travel_data.route_id)

        # RF13: Validar disponibilidade do ônibus
        self.bus_service.check_bus_availability(travel_data.bus_id, travel_data.date_time)

        travel = self.repository.create(travel_data.dict())
        # Busca novamente com JOIN para retornar relacionamentos carregados
        return self.repository.get_by_id(travel.id)

    def update_status(self, travel_id: int, new_status: TravelStatus):
        travel = self.repository.get_by_id(travel_id)
        if not travel:
            raise HTTPException(status_code=404, detail="Viagem não encontrada.")

        travel.status = new_status
        self.db.commit()
        return travel