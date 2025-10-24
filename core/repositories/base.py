from abc import ABC, abstractmethod
from typing import Generic, TypeVar, List, Optional

T = TypeVar("T")
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")


class AbstractRepository(ABC, Generic[T, CreateSchemaType, UpdateSchemaType]):
    """Generic abstract repository"""

    @abstractmethod
    def get_all(self) -> List[T]:
        """Get all records"""
        pass

    @abstractmethod
    def get_by_id(self, id: int) -> Optional[T]:
        """Get record by id"""
        pass

    @abstractmethod
    def create(self, obj_in: CreateSchemaType) -> T:
        """Create new record"""
        pass

    @abstractmethod
    def update(self, id: int, obj_in: UpdateSchemaType) -> Optional[T]:
        """Update record"""
        pass

    @abstractmethod
    def delete(self, id: int) -> bool:
        """Delete record"""
        pass
