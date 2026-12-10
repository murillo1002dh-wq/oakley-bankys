class BankSysError(Exception):
    """Excepción base del dominio BankSys."""


class ValidacionError(BankSysError):
    """Se lanza cuando un dato no cumple las reglas de validación de la entidad."""


class BaseDatosError(BankSysError):
    """Se lanza cuando ocurre un error en la conexión o ejecución en MySQL/MariaDB."""


class RegistroNoEncontradoError(BankSysError):
    """Se lanza cuando se consulta, actualiza o elimina un registro inexistente."""