from typing import Any, Dict, List, Optional, Tuple

import mysql.connector
from mysql.connector import Error as MySQLError

from config import Config
from utils.exceptions import BaseDatosError


class Database:
    """Única clase responsable de la conexión con MySQL/MariaDB y ejecución de SP."""

    def __init__(self, db_config: Optional[Dict[str, Any]] = None) -> None:
        self._config = db_config or Config.db_config()

    def conectar(self):
        try:
            return mysql.connector.connect(**self._config)
        except MySQLError as exc:
            raise BaseDatosError(f"Error de conexión a la base de datos: {exc.msg}") from exc

    def ejecutar_sp(
        self,
        nombre_sp: str,
        parametros: Tuple[Any, ...] = (),
        commit: bool = False,
    ) -> List[Dict[str, Any]]:
        """Ejecuta un procedimiento almacenado con callproc y retorna filas como diccionarios."""
        conexion = None
        cursor = None
        filas: List[Dict[str, Any]] = []

        try:
            conexion = self.conectar()
            cursor = conexion.cursor(dictionary=True)
            cursor.callproc(nombre_sp, parametros)

            for resultado in cursor.stored_results():
                filas.extend(resultado.fetchall())

            if commit:
                conexion.commit()

            return filas
        except MySQLError as exc:
            if conexion is not None:
                try:
                    conexion.rollback()
                except MySQLError:
                    pass
            mensaje = exc.msg if getattr(exc, "msg", None) else str(exc)
            raise BaseDatosError(f"Error en procedimiento '{nombre_sp}': {mensaje}") from exc
        finally:
            if cursor is not None:
                cursor.close()
            if conexion is not None and conexion.is_connected():
                conexion.close()