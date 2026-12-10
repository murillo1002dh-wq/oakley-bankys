from typing import Any, Dict, List, Optional

from models.base_model import BaseModel
from models.database import Database
from models.entities import CreditoOtorgado
from utils.validators import validar_texto_obligatorio


class CreditoModel(BaseModel):
    """Modelo de acceso a datos para la tabla creditos_otorgados."""

    def __init__(self, db: Optional[Database] = None) -> None:
        super().__init__(db=db)

    def _fila_a_entidad(self, fila: Dict[str, Any]) -> CreditoOtorgado:
        monto_raw = fila.get("monto_aprobado", 0.0)
        return CreditoOtorgado(
            id_prestamo=fila.get("id_prestamo"),
            id_cliente=int(fila.get("id_cliente", 0)),
            codigo_credito=fila.get("codigo_credito", ""),
            monto_aprobado=float(monto_raw) if monto_raw is not None else 0.0,
            estado=fila.get("estado", "ACTIVO"),
        )

    def listar_creditos(self) -> List[CreditoOtorgado]:
        return self.listar_todos("sp_ListarCreditos")

    def obtener_por_id(self, id_prestamo: int) -> Optional[CreditoOtorgado]:
        return super().obtener_por_id("sp_ObtenerCredito", id_prestamo)

    def buscar_creditos(self, texto: str) -> List[CreditoOtorgado]:
        texto_limpio = validar_texto_obligatorio(texto, "texto de búsqueda", min_len=1, max_len=100)
        filas = self._db.ejecutar_sp("sp_BuscarCreditos", (texto_limpio,), commit=False)
        return [self._fila_a_entidad(fila) for fila in filas]

    def insertar_credito(self, credito: CreditoOtorgado) -> None:
        self._db.ejecutar_sp(
            "sp_InsertarCredito",
            (
                credito.id_cliente,
                credito.codigo_credito,
                credito.monto_aprobado,
                credito.estado,
            ),
            commit=True,
        )

    def actualizar_credito(self, credito: CreditoOtorgado) -> None:
        self._db.ejecutar_sp(
            "sp_ActualizarCredito",
            (
                credito.id_prestamo,
                credito.monto_aprobado,
                credito.estado,
            ),
            commit=True,
        )

    def eliminar_por_id(self, id_prestamo: int) -> bool:
        return super().eliminar_por_id("sp_EliminarCredito", id_prestamo)