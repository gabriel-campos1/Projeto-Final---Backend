from sqlalchemy.orm import Session
from models.entities import Bus
from .base_repository import BaseRepository

class BusRepository(BaseRepository[Bus]):
    def __init__(self, db: Session):
        super().__init__(Bus, db)

    def get_by_plate(self, plate: str) -> Bus:
        # RF12: Garantir que a placa seja única
        return self.db.query(Bus).filter(Bus.plate == plate).first()