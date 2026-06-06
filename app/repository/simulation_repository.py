from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.simulation import Simulation
from app.repository.user_repository import get_user_by_id
from app.schemas.simulation import SimulationCreate, SimulationUpdate


def get_simulations(db: Session):
    return db.query(Simulation).all()


def get_simulation_by_id(db: Session, simulation_id: int):
    simulation = db.query(Simulation).filter(Simulation.id == simulation_id).first()
    if not simulation:
        raise HTTPException(status_code=404, detail="Simulation introuvable")
    return simulation


def create_simulation(db: Session, payload: SimulationCreate):
    get_user_by_id(db, payload.user_id)

    simulation = Simulation(**payload.model_dump())
    db.add(simulation)

    try:
        db.commit()
        db.refresh(simulation)
        return simulation
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer cette simulation")


def update_simulation(db: Session, simulation_id: int, payload: SimulationUpdate):
    simulation = get_simulation_by_id(db, simulation_id)

    update_data = payload.model_dump(exclude_unset=True)
    if "user_id" in update_data and update_data["user_id"] is not None:
        get_user_by_id(db, update_data["user_id"])

    for field, value in update_data.items():
        setattr(simulation, field, value)

    db.commit()
    db.refresh(simulation)
    return simulation


def delete_simulation(db: Session, simulation_id: int):
    simulation = get_simulation_by_id(db, simulation_id)
    db.delete(simulation)
    db.commit()
    return {"message": "Simulation supprimee"}
