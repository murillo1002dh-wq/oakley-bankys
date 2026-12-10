from typing import Any, Dict, List, Optional

from models.base_model import BaseModel
from models.database import Database
from models.entities import CuentaBancaria
from utils.validators import validar_texto_obligatorio


class CuentaModel(BaseModel):
    """Modelo de acceso a datos para la tabla cuentas_bancarias."""

    def __init__(self, db: Optional[Database] = None) -> None:
        super().__init__(db=db)

    def _fila_a_entidad(self, fila: Dict[str, Any]) -> CuentaBancaria:
        saldo_raw = fila.get("saldo", 0.0)
        return CuentaBancaria(
            numero_cuenta=fila.get("numero_cuenta", ""),
            id_cliente=int(fila.get("id_cliente", 0)),
            id_sucursal=int(fila.get("id_sucursal", 0)),
            tipo_cuenta=fila.get("tipo_cuenta", "Ahorros"),
            saldo=float(saldo_raw) if saldo_raw is not None else 0.0,
            estado=fila.get("estado", "ACTIVA"),
        )

    def listar_cuentas(self) -> List[CuentaBancaria]:
        return self.listar_todos("sp_ListarCuentas")

    def obtener_por_id(self, numero_cuenta: str) -> Optional[CuentaBancaria]:
        return super().obtener_por_id("sp_ObtenerCuenta", numero_cuenta)

    def buscar_cuentas(self, texto: str) -> List[CuentaBancaria]:
        texto_limpio = validar_texto_obligatorio(texto, "texto de búsqueda", min_len=1, max_len=100)
        filas = self._db.ejecutar_sp("sp_BuscarCuentas", (texto_limpio,), commit=False)
        return [self._fila_a_entidad(fila) for fila in filas]

    def insertar_cuenta(self, cuenta: CuentaBancaria) -> None:
        self._db.ejecutar_sp(
            "sp_InsertarCuenta",
            (
                cuenta.numero_cuenta,
                cuenta.id_cliente,
                cuenta.id_sucursal,
                cuenta.tipo_cuenta,
                cuenta.saldo,
                cuenta.estado,
            ),
            commit=True,
        )

    def actualizar_cuenta(self, cuenta: CuentaBancaria) -> None:
        self._db.ejecutar_sp(
            "sp_ActualizarCuenta",
            (
                cuenta.numero_cuenta,
                cuenta.id_sucursal,
                cuenta.tipo_cuenta,
                cuenta.estado,
            ),
            commit=True,
        )

    def eliminar_por_id(self, numero_cuenta: str) -> bool:
        return super().eliminar_por_id("sp_EliminarCuenta", numero_cuenta)