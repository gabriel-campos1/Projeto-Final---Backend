from http.client import HTTPException

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from core.deps import role_required
from models.entities import UserRole
from schemas.all_schemas import RouteCreate, RouteUpdate
from services.route_service import RouteService

router = APIRouter(prefix="/routes", tags=["Rotas"])

@router.post("/", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def create_route(route_in: RouteCreate, db: Session = Depends(get_db)):
    return RouteService(db).create_route(route_in)

@router.get("/")
def list_routes(db: Session = Depends(get_db)):
    return RouteService(db).repository.get_all()

@router.put("/{route_id}", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def update_route(route_id: int, route_in: RouteUpdate, db: Session = Depends(get_db)):
    return RouteService(db).update_route(route_id, route_in)

@router.delete("/{route_id}", dependencies=[Depends(role_required([UserRole.ADMIN]))])
def delete_route(route_id: int, db: Session = Depends(get_db)):
    success = RouteService(db).delete_route(route_id)
    if not success:
        raise HTTPException(status_code=404, detail="Rota não encontrada")
    return {"message": "Rota removida com sucesso"}