from sqlalchemy.orm import Session, joinedload
from typing import List
from models.entities import Attendance, AttendanceStatus, Travel
from .base_repository import BaseRepository

class AttendanceRepository(BaseRepository[Attendance]):
    def __init__(self, db: Session):
        super().__init__(Attendance, db)

    def get_by_id(self, id: int):
        """Sobrescreve get_by_id para fazer eager loading dos relacionamentos"""
        return (
            self.db.query(Attendance)
            .options(
                joinedload(Attendance.travel).joinedload(Travel.bus),
                joinedload(Attendance.travel).joinedload(Travel.route),
                joinedload(Attendance.student),
                joinedload(Attendance.confirmed_by)
            )
            .filter(Attendance.id == id)
            .first()
        )

    def get_all_by_travel(self, travel_id: int) -> List[Attendance]:
        """Busca todas as presenças de uma viagem com eager loading dos relacionamentos"""
        return (
            self.db.query(Attendance)
            .options(
                joinedload(Attendance.travel).joinedload(Travel.bus),
                joinedload(Attendance.travel).joinedload(Travel.route),
                joinedload(Attendance.student),
                joinedload(Attendance.confirmed_by)
            )
            .filter(Attendance.travel_id == travel_id)
            .all()
        )

    def get_student_attendance(self, travel_id: int, student_id: int):
        # RF09/RF27: Impedir mais de uma chamada na mesma viagem
        return self.db.query(Attendance).filter(
            Attendance.travel_id == travel_id,
            Attendance.student_id == student_id
        ).first()

    def count_confirmed(self, travel_id: int) -> int:
        return self.db.query(Attendance).filter(
            Attendance.travel_id == travel_id,
            Attendance.status == AttendanceStatus.CONFIRMED
        ).count()