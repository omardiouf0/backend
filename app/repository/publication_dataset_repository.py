from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.publication_dataset import PublicationDataset
from app.repository.dataset_repository import get_dataset_by_id
from app.repository.publication_repository import get_publication_by_id
from app.schemas.publication_dataset import PublicationDatasetCreate


def get_publication_datasets(db: Session):
    return db.query(PublicationDataset).all()


def get_publication_dataset_by_ids(db: Session, publication_id: int, dataset_id: int):
    publication_dataset = (
        db.query(PublicationDataset)
        .filter(
            PublicationDataset.publication_id == publication_id,
            PublicationDataset.dataset_id == dataset_id,
        )
        .first()
    )
    if not publication_dataset:
        raise HTTPException(status_code=404, detail="Lien publication-dataset introuvable")
    return publication_dataset


def create_publication_dataset(db: Session, payload: PublicationDatasetCreate):
    get_publication_by_id(db, payload.publication_id)
    get_dataset_by_id(db, payload.dataset_id)

    publication_dataset = PublicationDataset(**payload.model_dump())
    db.add(publication_dataset)

    try:
        db.commit()
        db.refresh(publication_dataset)
        return publication_dataset
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Ce lien publication-dataset existe deja")


def delete_publication_dataset(db: Session, publication_id: int, dataset_id: int):
    publication_dataset = get_publication_dataset_by_ids(db, publication_id, dataset_id)
    db.delete(publication_dataset)
    db.commit()
    return {"message": "Lien publication-dataset supprime"}
