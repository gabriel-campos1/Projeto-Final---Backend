from sqlalchemy.orm import Session, joinedload
from typing import List
from models.entities import Travel, TravelStatus
from .base_repository import BaseRepository
from datetime import datetime

class TravelRepository(BaseRepository[Travel]):
    def __init__(self, db: Session):
        super().__init__(Travel, db)

    def get_by_id(self, id: int):
        """Sobrescreve get_by_id para fazer eager loading dos relacionamentos bus e route"""
        return (
            self.db.query(Travel)
            .options(
                joinedload(Travel.bus),
                joinedload(Travel.route)
            )
            .filter(Travel.id == id)
            .first()
        )

    def get_all(self, skip: int = 0, limit: int = 100) -> List[Travel]:
        """Sobrescreve get_all para fazer eager loading dos relacionamentos bus e route"""
        return (
            self.db.query(Travel)
            .options(
                joinedload(Travel.bus),
                joinedload(Travel.route)
            )
            .offset(skip)
            .limit(limit)
            .all()
        )

    def check_bus_availability(self, bus_id: int, date_time: datetime):
        # RF13: Impedir que um ônibus esteja em duas viagens no mesmo horário
        return self.db.query(Travel).filter(
            Travel.bus_id == bus_id,
            Travel.date_time == date_time,
            Travel.status != TravelStatus.CANCELLED
        ).first()
