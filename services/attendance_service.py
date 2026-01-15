from sqlalchemy.orm import Session
from datetime import datetime
from repositories.attendance_repository import AttendanceRepository
from repositories.travel_repository import TravelRepository
from repositories.bus_repository import BusRepository
from models.entities import AttendanceStatus, TravelStatus, UserRole
from fastapi import HTTPException


class AttendanceService:
    def __init__(self, db: Session):
        self.db = db
        self.attendance_repo = AttendanceRepository(db)
        self.travel_repo = TravelRepository(db)
        self.bus_repo = BusRepository(db)

    def add_student_to_travel(self, travel_id: int, student_user):
        # RF10: Permitir apenas estudantes ativos
        if not student_user.is_active:
            raise HTTPException(status_code=400, detail="Usuário estudante está inativo.")

        travel = self.travel_repo.get_by_id(travel_id)
        # RF22: Apenas se status = ABERTA
        if travel.status != TravelStatus.OPEN:
            raise HTTPException(status_code=400, detail="A lista de presença está fechada para esta viagem.")

        # RF09/RF27: Unicidade - 1 estudante por viagem
        if self.attendance_repo.get_student_attendance(travel_id, student_user.id):
            raise HTTPException(status_code=400, detail="Estudante já registrado nesta viagem.")

        # RF14/RF23/RF24: Lógica de Capacidade e Lista de Espera
        bus = self.bus_repo.get_by_id(travel.bus_id)
        confirmed_count = self.attendance_repo.count_confirmed(travel_id)

        is_waitlist = confirmed_count >= bus.capacity

        attendance_data = {
            "travel_id": travel_id,
            "student_id": student_user.id,
            "status": AttendanceStatus.PENDING,
            "is_waitlist": is_waitlist
        }
        attendance = self.attendance_repo.create(attendance_data)
        # Busca novamente com JOIN para retornar relacionamentos carregados
        return self.attendance_repo.get_by_id(attendance.id)

    def confirm_presence(self, travel_id: int, student_id: int, confirmed_by):
        # RF25: Impedir alterações após encerramento
        travel = self.travel_repo.get_by_id(travel_id)
        if travel.status == TravelStatus.CLOSED:
            raise HTTPException(status_code=400, detail="Viagem encerrada. Não é possível alterar a chamada.")

        attendance = self.attendance_repo.get_student_attendance(travel_id, student_id)
        if not attendance:
            raise HTTPException(status_code=404, detail="Registro de chamada não encontrado.")

        # RF28/RF30/RF31: Registro de confirmação e auditoria
        attendance.status = AttendanceStatus.CONFIRMED
        attendance.confirmed_at = datetime.now()
        attendance.confirmed_by_id = confirmed_by.id

        self.db.commit()
        self.db.refresh(attendance)
        # Busca novamente com JOIN para retornar relacionamentos carregados
        return self.attendance_repo.get_by_id(attendance.id)

    def close_trip(self, travel_id: int):
        # RF05/RF32: Transformar chamada em registro oficial ao encerrar
        travel = self.travel_repo.get_by_id(travel_id)
        travel.status = TravelStatus.CLOSED
        self.db.commit()
        return {"message": "Viagem encerrada e chamada oficializada."}