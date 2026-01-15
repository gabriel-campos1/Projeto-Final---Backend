from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import role_required, get_current_user
from models.entities import UserRole, AttendanceStatus
from services.attendance_service import AttendanceService
from repositories.attendance_repository import AttendanceRepository

router = APIRouter(prefix="/attendances", tags=["Chamada / Presença"])

@router.get("/travel/{travel_id}")
def get_travel_attendances(travel_id: int, db: Session = Depends(get_db)):
    """Lista todos os estudantes de uma viagem"""
    attendance_repo = AttendanceRepository(db)
    return attendance_repo.get_all_by_travel(travel_id)

# RF08/RF26: Estudante entra na viagem
@router.post("/join/{travel_id}", dependencies=[Depends(role_required([UserRole.STUDENT]))])
def join_travel(travel_id: int, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    return AttendanceService(db).add_student_to_travel(travel_id, current_user)

# RF06/RF29: Estudante ou Responsável confirma presença
@router.post("/confirm/{travel_id}/{student_id}")
def confirm_presence(
    travel_id: int,
    student_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.ADMIN, UserRole.RESPONSIBLE, UserRole.STUDENT]))
):
    return AttendanceService(db).confirm_presence(travel_id, student_id, current_user)

# RF05/RF32: Responsável encerra a chamada da viagem
@router.post("/close/{travel_id}", dependencies=[Depends(role_required([UserRole.RESPONSIBLE, UserRole.ADMIN]))])
def close_attendance(travel_id: int, db: Session = Depends(get_db)):
    return AttendanceService(db).close_trip(travel_id)