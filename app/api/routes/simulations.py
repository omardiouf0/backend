from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_admin_user, get_current_user
from app.db.session import get_db
from app.models.user import User
from app.repository.simulation_repository import (
    create_simulation,
    delete_simulation,
    get_simulation_by_id,
    get_simulations,
    update_simulation,
)
from app.schemas.simulation import SimulationCreate, SimulationResponse, SimulationUpdate

router = APIRouter(prefix="/simulations", tags=["simulations"])


@router.get("/", response_model=list[SimulationResponse])
def read_simulations(db: Session = Depends(get_db)):
    """Lister toutes les simulations - Accès public."""
    return get_simulations(db)


@router.get("/{simulation_id}", response_model=SimulationResponse)
def read_simulation(simulation_id: int, db: Session = Depends(get_db)):
    """Voir une simulation - Accès public."""
    return get_simulation_by_id(db, simulation_id)


@router.post("/", response_model=SimulationResponse)
def add_simulation(
    payload: SimulationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Créer une simulation - Réservé aux admins."""
    return create_simulation(db, payload)


@router.put("/{simulation_id}", response_model=SimulationResponse)
def edit_simulation(
    simulation_id: int,
    payload: SimulationUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Modifier une simulation - Réservé aux admins."""
    return update_simulation(db, simulation_id, payload)


@router.delete("/{simulation_id}")
def remove_simulation(
    simulation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_admin_user),
):
    """Supprimer une simulation - Réservé aux admins."""
    return delete_simulation(db, simulation_id)
