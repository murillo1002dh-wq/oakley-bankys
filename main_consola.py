from controllers.banco_controller import BancoController
from views.console_view import ConsoleView


def main() -> None:
    controller = BancoController()
    view = ConsoleView()

    while True:
        opcion = view.mostrar_menu_principal()

        if opcion == "1":
            res = controller.listar_clientes()
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])
            if res["ok"]:
                view.mostrar_registros(res["datos"])

        elif opcion == "2":
            texto = view.pedir_texto("Texto a buscar (nombre, documento o correo)") or ""
            res = controller.buscar_clientes(texto)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])
            if res["ok"]:
                view.mostrar_registros(res["datos"])

        elif opcion == "3":
            nombre = view.pedir_texto("Nombre completo") or ""
            documento = view.pedir_texto("Documento") or ""
            telefono = view.pedir_texto("Teléfono (opcional)", permitir_vacio=True)
            correo = view.pedir_texto("Correo (opcional)", permitir_vacio=True)
            ingresos = view.pedir_decimal("Ingresos (opcional)", permitir_vacio=True)
            res = controller.crear_cliente(nombre, documento, telefono, correo, ingresos)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])

        elif opcion == "4":
            id_cliente = view.pedir_entero("ID del cliente a actualizar")
            nombre = view.pedir_texto("Nuevo nombre") or ""
            telefono = view.pedir_texto("Nuevo teléfono (opcional)", permitir_vacio=True)
            correo = view.pedir_texto("Nuevo correo (opcional)", permitir_vacio=True)
            ingresos = view.pedir_decimal("Nuevos ingresos (opcional)", permitir_vacio=True)
            res = controller.actualizar_cliente(id_cliente, nombre, telefono, correo, ingresos)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])

        elif opcion == "5":
            id_cliente = view.pedir_entero("ID del cliente a eliminar")
            res = controller.eliminar_cliente(id_cliente)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])

        elif opcion == "6":
            res = controller.listar_creditos()
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])
            if res["ok"]:
                view.mostrar_registros(res["datos"])

        elif opcion == "7":
            id_cliente = view.pedir_entero("ID del cliente")
            codigo_credito = view.pedir_texto("Código producto crédito (ej. CRE-LIB-01)") or ""
            monto = view.pedir_decimal("Monto aprobado") or 0.0
            estado = view.pedir_texto("Estado (ACTIVO, FINALIZADO, EN_MORA)") or "ACTIVO"
            res = controller.crear_credito(id_cliente, codigo_credito, monto, estado)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])

        elif opcion == "8":
            id_prestamo = view.pedir_entero("ID del crédito a eliminar")
            res = controller.eliminar_credito(id_prestamo)
            view.mostrar_mensaje(res["mensaje"], es_error=not res["ok"])

        elif opcion == "0":
            view.mostrar_mensaje("Saliendo de BankSys...")
            break
        else:
            view.mostrar_mensaje("Opción no válida.", es_error=True)


if __name__ == "__main__":
    main()