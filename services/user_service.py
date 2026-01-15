from sqlalchemy.orm import Session
from repositories.user_repository import UserRepository
from core.security import get_password_hash, verify_password, create_access_token
from fastapi import HTTPException, status
from schemas.all_schemas import UserCreate, UserUpdate


class UserService:
    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    def create_user(self, user_data: UserCreate):
        # RF07: Cadastro de usuários
        if self.repository.get_by_email(user_data.email):
            raise HTTPException(status_code=400, detail="Email já cadastrado.")

        user_dict = user_data.dict()
        user_dict["password"] = get_password_hash(user_dict["password"])
        return self.repository.create(user_dict)

    def authenticate_user(self, email, password):
        user = self.repository.get_by_email(email)
        if not user or not verify_password(password, user.password):
            raise HTTPException(status_code=401, detail="Credenciais inválidas.")

        token = create_access_token(data={"sub": user.email, "role": user.role})
        return {"access_token": token, "token_type": "bearer"}

    def update_user(self, user_id: int, user_in: UserUpdate):
        user = self.repository.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuário não encontrado")

        update_data = user_in.dict(exclude_unset=True)
        if "password" in update_data:
            update_data["password"] = get_password_hash(update_data["password"])

        for key, value in update_data.items():
            setattr(user, key, value)

        self.repository.db.commit()
        self.repository.db.refresh(user)
        return user

    def delete_user(self, user_id: int):
        return self.repository.delete(user_id)