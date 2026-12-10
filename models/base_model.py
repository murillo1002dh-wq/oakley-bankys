from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, TypeVar

from models.database import Database

T = TypeVar("T")


class BaseModel(ABC):
    """Clase base con operaciones genéricas respaldadas por procedimientos almacenados."""

    def __init__(self, db: Optional[Database] = None) -> None:
        self._db = db or Database()

    @property
    def db(self) -> Database:
        return self._db

    @abstractmethod
    def _fila_a_entidad(self, fila: Dict[str, Any]) -> T:
        """Convierte un diccionario de base de datos en una entidad del dominio."""

    def listar_todos(self, sp_listar: str) -> List[T]:
        filas = self._db.ejecutar_sp(sp_listar, (), commit=False)
        return [self._fila_a_entidad(fila) for fila in filas]

    def obtener_por_id(self, sp_obtener: str, identificador: Any) -> Optional[T]:
        filas = self._db.ejecutar_sp(sp_obtener, (identificador,), commit=False)
        if not filas:
            return None
        return self._fila_a_entidad(filas[0])

    def eliminar_por_id(self, sp_eliminar: str, identificador: Any) -> bool:
        self._db.ejecutar_sp(sp_eliminar, (identificador,), commit=True)
        return True