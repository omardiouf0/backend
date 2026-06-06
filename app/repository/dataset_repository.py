from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.dataset import Dataset
from app.schemas.dataset import DatasetCreate, DatasetUpdate


def get_datasets(db: Session):
    return db.query(Dataset).all()


def get_dataset_by_id(db: Session, dataset_id: int):
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset introuvable")
    return dataset


def create_dataset(db: Session, payload: DatasetCreate):
    dataset = Dataset(**payload.model_dump())
    db.add(dataset)

    try:
        db.commit()
        db.refresh(dataset)
        return dataset
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Impossible de creer ce dataset")


def update_dataset(db: Session, dataset_id: int, payload: DatasetUpdate):
    dataset = get_dataset_by_id(db, dataset_id)

    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(dataset, field, value)

    db.commit()
    db.refresh(dataset)
    return dataset


def delete_dataset(db: Session, dataset_id: int):
    dataset = get_dataset_by_id(db, dataset_id)
    db.delete(dataset)
    db.commit()
    return {"message": "Dataset supprime"}
