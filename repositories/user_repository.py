from sqlalchemy.orm import Session
from models.entities import User
from .base_repository import BaseRepository

class UserRepository(BaseRepository[User]):
    def __init__(self, db: Session):
        super().__init__(User, db)

    def get_by_email(self, email: str) -> User:
        return self.db.query(User).filter(User.email == email).first()