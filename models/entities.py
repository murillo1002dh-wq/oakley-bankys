from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

from utils.exceptions import ValidacionError
from utils.validators import (
    validar_correo,
    validar_estado_permitido,
    validar_numero_no_negativo,
    validar_numero_positivo,
    validar_texto_obligatorio,
)

ESTADOS_CUENTA = ("ACTIVA", "INACTIVA", "BLOQUEADA")
TIPOS_CUENTA = ("Ahorros", "Corriente")
ESTADOS_CREDITO = ("ACTIVO", "FINALIZADO", "EN_MORA")
ESTADOS_CUOTA = ("PENDIENTE", "PAGADA", "EN_MORA")
TIPOS_TRANSACCION = ("DEPOSITO", "RETIRO", "TRANSFERENCIA")


class EntidadBase(ABC):
    """Contrato polimórfico común para las entidades del dominio bancario."""

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convierte la entidad a diccionario."""

    @abstractmethod
    def __str__(self) -> str:
        """Representación legible del objeto."""


class Persona(EntidadBase):
    """Clase base con encapsulamiento y validación de propiedades."""

    def __init__(self, nombre: str, telefono: Optional[str] = None) -> None:
        self.nombre = nombre
        self.telefono = telefono

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        self._nombre = validar_texto_obligatorio(valor, "nombre", min_len=2, max_len=100)

    @property
    def telefono(self) -> Optional[str]:
        return self._telefono

    @telefono.setter
    def telefono(self, valor: Optional[str]) -> None:
        if valor is None or not str(valor).strip():
            self._telefono = None
            return
        limpio = str(valor).strip()
        if len(limpio) < 7 or len(limpio) > 20:
            raise ValidacionError("El campo 'telefono' debe tener entre 7 y 20 caracteres.")
        self._telefono = limpio

    def to_dict(self) -> Dict[str, Any]:
        return {"nombre": self._nombre, "telefono": self._telefono}

    def __str__(self) -> str:
        return f"Persona: {self._nombre}"


class Cliente(Persona):
    """Entidad Cliente que hereda de Persona."""

    def __init__(
        self,
        nombre: str,
        documento: str,
        telefono: Optional[str] = None,
        correo: Optional[str] = None,
        ingresos: Optional[float] = None,
        id_cliente: Optional[int] = None,
    ) -> None:
        super().__init__(nombre=nombre, telefono=telefono)
        self._id_cliente = id_cliente
        self.documento = documento
        self.correo = correo
        self.ingresos = ingresos

    @property
    def id_cliente(self) -> Optional[int]:
        return self._id_cliente

    @property
    def documento(self) -> str:
        return self._documento

    @documento.setter
    def documento(self, valor: str) -> None:
        self._documento = validar_texto_obligatorio(valor, "documento", min_len=5, max_len=20)

    @property
    def correo(self) -> Optional[str]:
        return self._correo

    @correo.setter
    def correo(self, valor: Optional[str]) -> None:
        self._correo = validar_correo(valor, obligatorio=False)

    @property
    def ingresos(self) -> Optional[float]:
        return self._ingresos

    @ingresos.setter
    def ingresos(self, valor: Optional[float]) -> None:
        self._ingresos = validar_numero_no_negativo(valor, "ingresos", permitir_none=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_cliente": self._id_cliente,
            "nombre": self._nombre,
            "documento": self._documento,
            "telefono": self._telefono,
            "correo": self._correo,
            "ingresos": self._ingresos,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_cliente} - " if self._id_cliente is not None else ""
        ingresos_str = f"${self._ingresos:,.2f}" if self._ingresos is not None else "N/A"
        return (
            f"{prefijo}{self._nombre} | Doc: {self._documento} | "
            f"Tel: {self._telefono or 'N/A'} | Correo: {self._correo or 'N/A'} | "
            f"Ingresos: {ingresos_str}"
        )


class Empleado(Persona):
    """Entidad Empleado que hereda de Persona e incluye ruta_foto."""

    def __init__(
        self,
        nombre: str,
        id_sucursal: int,
        cargo: Optional[str] = None,
        ruta_foto: Optional[str] = None,
        telefono: Optional[str] = None,
        id_empleado: Optional[int] = None,
    ) -> None:
        super().__init__(nombre=nombre, telefono=telefono)
        self._id_empleado = id_empleado
        self.id_sucursal = id_sucursal
        self.cargo = cargo
        self.ruta_foto = ruta_foto

    @property
    def id_empleado(self) -> Optional[int]:
        return self._id_empleado

    @property
    def id_sucursal(self) -> int:
        return self._id_sucursal

    @id_sucursal.setter
    def id_sucursal(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_sucursal' debe ser un entero positivo.")
        self._id_sucursal = valor

    @property
    def cargo(self) -> Optional[str]:
        return self._cargo

    @cargo.setter
    def cargo(self, valor: Optional[str]) -> None:
        if valor is None or not valor.strip():
            self._cargo = None
            return
        self._cargo = validar_texto_obligatorio(valor, "cargo", min_len=2, max_len=50)

    @property
    def ruta_foto(self) -> Optional[str]:
        return self._ruta_foto

    @ruta_foto.setter
    def ruta_foto(self, valor: Optional[str]) -> None:
        if valor is None or not valor.strip():
            self._ruta_foto = None
            return
        self._ruta_foto = validar_texto_obligatorio(valor, "ruta_foto", min_len=3, max_len=255)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_empleado": self._id_empleado,
            "id_sucursal": self._id_sucursal,
            "nombre": self._nombre,
            "cargo": self._cargo,
            "ruta_foto": self._ruta_foto,
            "telefono": self._telefono,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_empleado} - " if self._id_empleado is not None else ""
        return (
            f"{prefijo}{self._nombre} | Cargo: {self._cargo or 'N/A'} | "
            f"Sucursal: {self._id_sucursal} | Foto: {self._ruta_foto or 'N/A'}"
        )


class CuentaBancaria(EntidadBase):
    """Entidad de cuenta bancaria."""

    def __init__(
        self,
        numero_cuenta: str,
        id_cliente: int,
        id_sucursal: int,
        tipo_cuenta: str,
        saldo: float = 0.0,
        estado: str = "ACTIVA",
    ) -> None:
        self.numero_cuenta = numero_cuenta
        self.id_cliente = id_cliente
        self.id_sucursal = id_sucursal
        self.tipo_cuenta = tipo_cuenta
        self.saldo = saldo
        self.estado = estado

    @property
    def numero_cuenta(self) -> str:
        return self._numero_cuenta

    @numero_cuenta.setter
    def numero_cuenta(self, valor: str) -> None:
        self._numero_cuenta = validar_texto_obligatorio(
            valor, "numero_cuenta", min_len=3, max_len=20
        )

    @property
    def id_cliente(self) -> int:
        return self._id_cliente

    @id_cliente.setter
    def id_cliente(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_cliente' debe ser un entero positivo.")
        self._id_cliente = valor

    @property
    def id_sucursal(self) -> int:
        return self._id_sucursal

    @id_sucursal.setter
    def id_sucursal(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_sucursal' debe ser un entero positivo.")
        self._id_sucursal = valor

    @property
    def tipo_cuenta(self) -> str:
        return self._tipo_cuenta

    @tipo_cuenta.setter
    def tipo_cuenta(self, valor: str) -> None:
        self._tipo_cuenta = validar_estado_permitido(valor, TIPOS_CUENTA, "tipo_cuenta")

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float) -> None:
        self._saldo = validar_numero_no_negativo(valor, "saldo", permitir_none=False) or 0.0

    @property
    def estado(self) -> str:
        return self._estado

    @estado.setter
    def estado(self, valor: str) -> None:
        self._estado = validar_estado_permitido(valor, ESTADOS_CUENTA, "estado")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "numero_cuenta": self._numero_cuenta,
            "id_cliente": self._id_cliente,
            "id_sucursal": self._id_sucursal,
            "tipo_cuenta": self._tipo_cuenta,
            "saldo": self._saldo,
            "estado": self._estado,
        }

    def __str__(self) -> str:
        return (
            f"Cuenta {self._numero_cuenta} ({self._tipo_cuenta}) | "
            f"Cliente: {self._id_cliente} | Sucursal: {self._id_sucursal} | "
            f"Saldo: ${self._saldo:,.2f} | Estado: {self._estado}"
        )


class CreditoOtorgado(EntidadBase):
    """Entidad maestra de crédito otorgado."""

    def __init__(
        self,
        id_cliente: int,
        codigo_credito: str,
        monto_aprobado: float,
        estado: str = "ACTIVO",
        id_prestamo: Optional[int] = None,
    ) -> None:
        self._id_prestamo = id_prestamo
        self.id_cliente = id_cliente
        self.codigo_credito = codigo_credito
        self.monto_aprobado = monto_aprobado
        self.estado = estado

    @property
    def id_prestamo(self) -> Optional[int]:
        return self._id_prestamo

    @property
    def id_cliente(self) -> int:
        return self._id_cliente

    @id_cliente.setter
    def id_cliente(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_cliente' debe ser un entero positivo.")
        self._id_cliente = valor

    @property
    def codigo_credito(self) -> str:
        return self._codigo_credito

    @codigo_credito.setter
    def codigo_credito(self, valor: str) -> None:
        self._codigo_credito = validar_texto_obligatorio(
            valor, "codigo_credito", min_len=2, max_len=20
        )

    @property
    def monto_aprobado(self) -> float:
        return self._monto_aprobado

    @monto_aprobado.setter
    def monto_aprobado(self, valor: float) -> None:
        self._monto_aprobado = validar_numero_positivo(valor, "monto_aprobado")

    @property
    def estado(self) -> str:
        return self._estado

    @estado.setter
    def estado(self, valor: str) -> None:
        self._estado = validar_estado_permitido(valor, ESTADOS_CREDITO, "estado")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_prestamo": self._id_prestamo,
            "id_cliente": self._id_cliente,
            "codigo_credito": self._codigo_credito,
            "monto_aprobado": self._monto_aprobado,
            "estado": self._estado,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_prestamo} - " if self._id_prestamo is not None else ""
        return (
            f"Crédito {prefijo}Cliente: {self._id_cliente} | "
            f"Producto: {self._codigo_credito} | Monto: ${self._monto_aprobado:,.2f} | "
            f"Estado: {self._estado}"
        )


class CuotaCredito(EntidadBase):
    """Entidad detalle de cuota de crédito."""

    def __init__(
        self,
        id_prestamo: int,
        numero_cuota: int,
        monto_cuota: float,
        estado_cuota: str = "PENDIENTE",
        id_cuota: Optional[int] = None,
    ) -> None:
        self._id_cuota = id_cuota
        self.id_prestamo = id_prestamo
        self.numero_cuota = numero_cuota
        self.monto_cuota = monto_cuota
        self.estado_cuota = estado_cuota

    @property
    def id_cuota(self) -> Optional[int]:
        return self._id_cuota

    @property
    def id_prestamo(self) -> int:
        return self._id_prestamo

    @id_prestamo.setter
    def id_prestamo(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_prestamo' debe ser un entero positivo.")
        self._id_prestamo = valor

    @property
    def numero_cuota(self) -> int:
        return self._numero_cuota

    @numero_cuota.setter
    def numero_cuota(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'numero_cuota' debe ser un entero positivo.")
        self._numero_cuota = valor

    @property
    def monto_cuota(self) -> float:
        return self._monto_cuota

    @monto_cuota.setter
    def monto_cuota(self, valor: float) -> None:
        self._monto_cuota = validar_numero_positivo(valor, "monto_cuota")

    @property
    def estado_cuota(self) -> str:
        return self._estado_cuota

    @estado_cuota.setter
    def estado_cuota(self, valor: str) -> None:
        self._estado_cuota = validar_estado_permitido(valor, ESTADOS_CUOTA, "estado_cuota")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_cuota": self._id_cuota,
            "id_prestamo": self._id_prestamo,
            "numero_cuota": self._numero_cuota,
            "monto_cuota": self._monto_cuota,
            "estado_cuota": self._estado_cuota,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_cuota} - " if self._id_cuota is not None else ""
        return (
            f"Cuota {prefijo}Préstamo: {self._id_prestamo} | N° {self._numero_cuota} | "
            f"Monto: ${self._monto_cuota:,.2f} | Estado: {self._estado_cuota}"
        )


class Garantia(EntidadBase):
    """Entidad de garantía asociada a un crédito otorgado."""

    def __init__(
        self,
        id_prestamo: int,
        tipo_garantia: str,
        valor: float,
        id_garantia: Optional[int] = None,
    ) -> None:
        self._id_garantia = id_garantia
        self.id_prestamo = id_prestamo
        self.tipo_garantia = tipo_garantia
        self.valor = valor

    @property
    def id_garantia(self) -> Optional[int]:
        return self._id_garantia

    @property
    def id_prestamo(self) -> int:
        return self._id_prestamo

    @id_prestamo.setter
    def id_prestamo(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_prestamo' debe ser un entero positivo.")
        self._id_prestamo = valor

    @property
    def tipo_garantia(self) -> str:
        return self._tipo_garantia

    @tipo_garantia.setter
    def tipo_garantia(self, valor: str) -> None:
        self._tipo_garantia = validar_texto_obligatorio(
            valor, "tipo_garantia", min_len=2, max_len=50
        )

    @property
    def valor(self) -> float:
        return self._valor

    @valor.setter
    def valor(self, valor: float) -> None:
        self._valor = validar_numero_positivo(valor, "valor")

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_garantia": self._id_garantia,
            "id_prestamo": self._id_prestamo,
            "tipo_garantia": self._tipo_garantia,
            "valor": self._valor,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_garantia} - " if self._id_garantia is not None else ""
        return (
            f"Garantía {prefijo}Préstamo: {self._id_prestamo} | "
            f"Tipo: {self._tipo_garantia} | Valor: ${self._valor:,.2f}"
        )


class Transaccion(EntidadBase):
    """Entidad de transacción bancaria."""

    def __init__(
        self,
        numero_cuenta: str,
        id_empleado: int,
        tipo: str,
        monto: float,
        fecha_hora: Optional[str] = None,
        id_transaccion: Optional[int] = None,
    ) -> None:
        self._id_transaccion = id_transaccion
        self.numero_cuenta = numero_cuenta
        self.id_empleado = id_empleado
        self.tipo = tipo
        self.monto = monto
        self._fecha_hora = fecha_hora

    @property
    def id_transaccion(self) -> Optional[int]:
        return self._id_transaccion

    @property
    def numero_cuenta(self) -> str:
        return self._numero_cuenta

    @numero_cuenta.setter
    def numero_cuenta(self, valor: str) -> None:
        self._numero_cuenta = validar_texto_obligatorio(
            valor, "numero_cuenta", min_len=3, max_len=20
        )

    @property
    def id_empleado(self) -> int:
        return self._id_empleado

    @id_empleado.setter
    def id_empleado(self, valor: int) -> None:
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValidacionError("El campo 'id_empleado' debe ser un entero positivo.")
        self._id_empleado = valor

    @property
    def tipo(self) -> str:
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str) -> None:
        self._tipo = validar_estado_permitido(valor, TIPOS_TRANSACCION, "tipo")

    @property
    def monto(self) -> float:
        return self._monto

    @monto.setter
    def monto(self, valor: float) -> None:
        self._monto = validar_numero_positivo(valor, "monto")

    @property
    def fecha_hora(self) -> Optional[str]:
        return self._fecha_hora

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id_transaccion": self._id_transaccion,
            "numero_cuenta": self._numero_cuenta,
            "id_empleado": self._id_empleado,
            "tipo": self._tipo,
            "monto": self._monto,
            "fecha_hora": str(self._fecha_hora) if self._fecha_hora is not None else None,
        }

    def __str__(self) -> str:
        prefijo = f"#{self._id_transaccion} - " if self._id_transaccion is not None else ""
        return (
            f"Transacción {prefijo}Cuenta: {self._numero_cuenta} | Tipo: {self._tipo} | "
            f"Monto: ${self._monto:,.2f} | Empleado: {self._id_empleado}"
        )