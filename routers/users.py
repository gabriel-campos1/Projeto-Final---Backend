from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import role_required
from models.entities import UserRole
from schemas.all_schemas import UserOut, UserUpdate
from services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Usuários (Gestão)"])

@router.get("/", response_model=list[UserOut], dependencies=[Depends(role_required([UserRole.ADMIN, UserRole.RESPONSIBLE]))])
def list_users(db: Session = Depends(get_db)):
    return UserService(db).repository.get_all()

@router.put("/{user_id}", response_model=UserOut, dependencies=[Depends(role_required([UserRole.ADMIN]))])
def update_user_profile(user_id: int, user_in: UserUpdate, db: Session = Depends(get_db)):
    return UserService(db).update_user(user_id, user_in)

@router.delete("/{user_id}", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    if not UserService(db).delete_user(user_id):
        raise HTTPException(status_code=404, detail="Usuário não encontrado")
    return {"message": "Usuário removido com sucesso"}