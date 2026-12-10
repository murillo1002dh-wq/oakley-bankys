from typing import Any, Dict, Optional

from models.cliente_model import ClienteModel
from models.cuenta_model import CuentaModel
from models.credito_model import CreditoModel
from models.database import Database
from models.entities import Cliente, CuentaBancaria, CreditoOtorgado
from utils.exceptions import BaseDatosError, ValidacionError


class BancoController:
    """Coordina las operaciones entre la vista de consola y la capa Modelo."""

    def __init__(self, db: Optional[Database] = None) -> None:
        self._db = db or Database()
        self._cliente_model = ClienteModel(self._db)
        self._cuenta_model = CuentaModel(self._db)
        self._credito_model = CreditoModel(self._db)

    def listar_clientes(self) -> Dict[str, Any]:
        try:
            clientes = self._cliente_model.listar_clientes()
            return {
                "ok": True,
                "datos": [c.to_dict() for c in clientes],
                "mensaje": f"Se encontraron {len(clientes)} cliente(s).",
            }
        except BaseDatosError as exc:
            return {"ok": False, "datos": [], "mensaje": str(exc)}

    def buscar_clientes(self, texto: str) -> Dict[str, Any]:
        try:
            clientes = self._cliente_model.buscar_clientes(texto)
            return {
                "ok": True,
                "datos": [c.to_dict() for c in clientes],
                "mensaje": f"Resultados de búsqueda para '{texto}': {len(clientes)}.",
            }
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": [], "mensaje": str(exc)}

    def crear_cliente(
        self,
        nombre: str,
        documento: str,
        telefono: Optional[str],
        correo: Optional[str],
        ingresos: Optional[float],
    ) -> Dict[str, Any]:
        try:
            cliente = Cliente(
                nombre=nombre,
                documento=documento,
                telefono=telefono,
                correo=correo,
                ingresos=ingresos,
            )
            self._cliente_model.insertar_cliente(cliente)
            return {"ok": True, "datos": cliente.to_dict(), "mensaje": "Cliente creado con éxito."}
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": None, "mensaje": str(exc)}

    def actualizar_cliente(
        self,
        id_cliente: int,
        nombre: str,
        telefono: Optional[str],
        correo: Optional[str],
        ingresos: Optional[float],
    ) -> Dict[str, Any]:
        try:
            actual = self._cliente_model.obtener_por_id(id_cliente)
            if not actual:
                return {"ok": False, "datos": None, "mensaje": f"No existe un cliente con ID {id_cliente}."}

            cliente = Cliente(
                id_cliente=id_cliente,
                nombre=nombre,
                documento=actual.documento,
                telefono=telefono,
                correo=correo,
                ingresos=ingresos,
            )
            self._cliente_model.actualizar_cliente(cliente)
            return {
                "ok": True,
                "datos": cliente.to_dict(),
                "mensaje": f"Cliente ID {id_cliente} actualizado correctamente.",
            }
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": None, "mensaje": str(exc)}

    def eliminar_cliente(self, id_cliente: int) -> Dict[str, Any]:
        try:
            self._cliente_model.eliminar_por_id(id_cliente)
            return {"ok": True, "datos": None, "mensaje": f"Cliente ID {id_cliente} eliminado correctamente."}
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": None, "mensaje": str(exc)}

    def listar_creditos(self) -> Dict[str, Any]:
        try:
            creditos = self._credito_model.listar_creditos()
            return {
                "ok": True,
                "datos": [cr.to_dict() for cr in creditos],
                "mensaje": f"Se encontraron {len(creditos)} crédito(s).",
            }
        except BaseDatosError as exc:
            return {"ok": False, "datos": [], "mensaje": str(exc)}

    def crear_credito(
        self,
        id_cliente: int,
        codigo_credito: str,
        monto_aprobado: float,
        estado: str = "ACTIVO",
    ) -> Dict[str, Any]:
        try:
            credito = CreditoOtorgado(
                id_cliente=id_cliente,
                codigo_credito=codigo_credito,
                monto_aprobado=monto_aprobado,
                estado=estado,
            )
            self._credito_model.insertar_credito(credito)
            return {"ok": True, "datos": credito.to_dict(), "mensaje": "Crédito otorgado creado con éxito."}
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": None, "mensaje": str(exc)}

    def eliminar_credito(self, id_prestamo: int) -> Dict[str, Any]:
        try:
            self._credito_model.eliminar_por_id(id_prestamo)
            return {
                "ok": True,
                "datos": None,
                "mensaje": f"Crédito ID {id_prestamo} eliminado correctamente.",
            }
        except (ValidacionError, BaseDatosError) as exc:
            return {"ok": False, "datos": None, "mensaje": str(exc)}