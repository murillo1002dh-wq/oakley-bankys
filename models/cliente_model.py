from typing import Any, Dict, List, Optional

from models.base_model import BaseModel
from models.database import Database
from models.entities import Cliente
from utils.validators import validar_texto_obligatorio


class ClienteModel(BaseModel):
    """Modelo de acceso a datos para la tabla clientes usando procedimientos almacenados."""

    def __init__(self, db: Optional[Database] = None) -> None:
        super().__init__(db=db)

    def _fila_a_entidad(self, fila: Dict[str, Any]) -> Cliente:
        ingresos_raw = fila.get("ingresos")
        ingresos = float(ingresos_raw) if ingresos_raw is not None else None
        return Cliente(
            id_cliente=fila.get("id_cliente"),
            nombre=fila.get("nombre", ""),
            documento=fila.get("documento", ""),
            telefono=fila.get("telefono"),
            correo=fila.get("correo"),
            ingresos=ingresos,
        )

    def listar_clientes(self) -> List[Cliente]:
        return self.listar_todos("sp_ListarClientes")

    def obtener_por_id(self, id_cliente: int) -> Optional[Cliente]:
        return super().obtener_por_id("sp_ObtenerCliente", id_cliente)

    def buscar_clientes(self, texto: str) -> List[Cliente]:
        texto_limpio = validar_texto_obligatorio(texto, "texto de búsqueda", min_len=1, max_len=100)
        filas = self._db.ejecutar_sp("sp_BuscarClientes", (texto_limpio,), commit=False)
        return [self._fila_a_entidad(fila) for fila in filas]

    def insertar_cliente(self, cliente: Cliente) -> None:
        self._db.ejecutar_sp(
            "sp_InsertarCliente",
            (
                cliente.nombre,
                cliente.documento,
                cliente.telefono,
                cliente.correo,
                cliente.ingresos,
            ),
            commit=True,
        )

    def actualizar_cliente(self, cliente: Cliente) -> None:
        self._db.ejecutar_sp(
            "sp_ActualizarCliente",
            (
                cliente.id_cliente,
                cliente.nombre,
                cliente.telefono,
                cliente.correo,
                cliente.ingresos,
            ),
            commit=True,
        )

    def eliminar_por_id(self, id_cliente: int) -> bool:
        return super().eliminar_por_id("sp_EliminarCliente", id_cliente)