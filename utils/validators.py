import re
from typing import Iterable, Optional

from utils.exceptions import ValidacionError

_CORREO_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validar_texto_obligatorio(
    valor: Optional[str],
    campo: str,
    min_len: int = 1,
    max_len: Optional[int] = None,
) -> str:
    if not isinstance(valor, str) or not valor.strip():
        raise ValidacionError(f"El campo '{campo}' es obligatorio.")

    texto = valor.strip()
    if len(texto) < min_len:
        raise ValidacionError(
            f"El campo '{campo}' debe tener al menos {min_len} carácter(es)."
        )
    if max_len is not None and len(texto) > max_len:
        raise ValidacionError(
            f"El campo '{campo}' no puede superar los {max_len} caracteres."
        )
    return texto


def validar_numero_positivo(valor: float | int, campo: str) -> float:
    try:
        numero = float(valor)
    except (TypeError, ValueError) as exc:
        raise ValidacionError(f"El campo '{campo}' debe ser un número válido.") from exc

    if numero <= 0:
        raise ValidacionError(f"El campo '{campo}' debe ser mayor que cero.")
    return round(numero, 2)


def validar_numero_no_negativo(
    valor: Optional[float | int],
    campo: str,
    permitir_none: bool = False,
) -> Optional[float]:
    if valor is None and permitir_none:
        return None

    try:
        numero = float(valor)
    except (TypeError, ValueError) as exc:
        raise ValidacionError(f"El campo '{campo}' debe ser un número válido.") from exc

    if numero < 0:
        raise ValidacionError(f"El campo '{campo}' no puede ser negativo.")
    return round(numero, 2)


def validar_correo(correo: Optional[str], obligatorio: bool = False) -> Optional[str]:
    if correo is None or not correo.strip():
        if obligatorio:
            raise ValidacionError("El campo 'correo' es obligatorio.")
        return None

    limpio = correo.strip()
    if not _CORREO_REGEX.match(limpio):
        raise ValidacionError("El formato del correo electrónico no es válido.")
    return limpio


def validar_estado_permitido(
    valor: Optional[str],
    permitidos: Iterable[str],
    campo: str = "estado",
) -> str:
    texto = validar_texto_obligatorio(valor, campo)
    opciones = list(permitidos)
    if texto not in opciones:
        raise ValidacionError(
            f"El campo '{campo}' debe ser uno de: {', '.join(opciones)}."
        )
    return texto