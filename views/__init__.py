from typing import Any, Dict, List, Optional


class ConsoleView:
    """Vista de consola: única capa encargada de imprimir y leer entradas del usuario."""

    def mostrar_menu_principal(self) -> str:
        print("\n=== BANKSYS - PRUEBA MVC POR CONSOLA ===")
        print("1. Listar clientes")
        print("2. Buscar clientes")
        print("3. Crear cliente")
        print("4. Actualizar cliente")
        print("5. Eliminar cliente")
        print("6. Listar créditos otorgados")
        print("7. Crear crédito otorgado")
        print("8. Eliminar crédito otorgado")
        print("0. Salir")
        return input("Selecciona una opción: ").strip()

    def mostrar_mensaje(self, mensaje: str, es_error: bool = False) -> None:
        prefijo = "[ERROR]" if es_error else "[OK]"
        print(f"{prefijo} {mensaje}")

    def mostrar_registros(self, registros: List[Dict[str, Any]]) -> None:
        if not registros:
            print("No hay registros para mostrar.")
            return
        print("-" * 60)
        for item in registros:
            resumen = " | ".join(f"{k}: {v}" for k, v in item.items())
            print(resumen)
        print("-" * 60)

    def pedir_texto(self, etiqueta: str, permitir_vacio: bool = False) -> Optional[str]:
        while True:
            valor = input(f"{etiqueta}: ").strip()
            if valor or permitir_vacio:
                return valor if valor else None
            print("Este campo no puede quedar vacío.")

    def pedir_entero(self, etiqueta: str) -> int:
        while True:
            raw = input(f"{etiqueta}: ").strip()
            try:
                return int(raw)
            except ValueError:
                print("Ingresa un número entero válido.")

    def pedir_decimal(self, etiqueta: str, permitir_vacio: bool = False) -> Optional[float]:
        while True:
            raw = input(f"{etiqueta}: ").strip()
            if not raw and permitir_vacio:
                return None
            try:
                return float(raw)
            except ValueError:
                print("Ingresa un número decimal válido.")