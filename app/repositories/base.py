from typing import Generic, TypeVar, Type

from sqlalchemy import select
from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(Generic[T]):
    def __init__(self, model: Type[T], db: Session):
        self.model = model
        self.db = db

    # READ
    def find(self, id: int) -> T | None:
        stmt = select(self.model).where(self.model.id == id)
        return self.db.scalar(stmt)

    def all(self) -> list[T]:
        stmt = select(self.model)
        return list(self.db.scalars(stmt).all())

    def search(self, **filters) -> list[T]:
        stmt = select(self.model).filter_by(**filters)
        return list(self.db.scalars(stmt).all())

    def first(self, **filters) -> T | None:
        stmt = select(self.model).filter_by(**filters)
        return self.db.scalars(stmt).first()

    # WRITE
    def create(self, instance: T) -> T:
        self.db.add(instance)
        self.db.commit()
        self.db.refresh(instance)
        return instance

    def update(self, instance: T) -> T:
        self.db.commit()
        self.db.refresh(instance)
        return instance

    def delete(self, instance: T) -> None:
        self.db.delete(instance)
        self.db.commit()