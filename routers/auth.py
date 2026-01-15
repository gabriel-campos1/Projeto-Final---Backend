from fastapi import APIRouter, Depends, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import get_current_user
from services.user_service import UserService
from schemas.all_schemas import UserCreate, UserOut, Token, UserLogin
from models.entities import User

router = APIRouter(prefix="/auth", tags=["Autenticação"])

@router.post("/signup", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.create_user(user_in)

@router.post("/login", response_model=Token)
def login(login_data: UserLogin, db: Session = Depends(get_db)):
    service = UserService(db)
    return service.authenticate_user(login_data.email, login_data.password)

@router.get("/me", response_model=UserOut)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return current_user