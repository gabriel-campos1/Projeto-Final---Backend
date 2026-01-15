from sqlalchemy.orm import Session
from repositories.base_repository import BaseRepository
from models.entities import Route
from fastapi import HTTPException

from schemas.all_schemas import RouteUpdate


class RouteService:
    def __init__(self, db: Session):
        self.repository = BaseRepository(Route, db)

    def create_route(self, route_data):
        # RF15: Cadastro de rotas
        return self.repository.create(route_data.dict())

    def get_active_route(self, route_id: int):
        # RF17: Apenas rotas ativas para novas viagens
        route = self.repository.get_by_id(route_id)
        if not route or not route.is_active:
            raise HTTPException(status_code=400, detail="Rota inativa ou inexistente.")
        return route

    def update_route(self, route_id: int, route_in: RouteUpdate):
        route = self.repository.get_by_id(route_id)
        if not route:
            raise HTTPException(status_code=404, detail="Rota não encontrada")

        for key, value in route_in.dict(exclude_unset=True).items():
            setattr(route, key, value)

        self.repository.db.commit()
        self.repository.db.refresh(route)
        return route

    def delete_route(self, route_id: int):
        # RF18: Poderíamos adicionar uma trava aqui se a rota estiver em viagens futuras
        return self.repository.delete(route_id)