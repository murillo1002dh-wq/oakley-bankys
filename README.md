# BankSys - Aplicación POO y Patrón MVC (Conocimiento)

Sistema de gestión bancaria sobre la base de datos **banksys** en MySQL/MariaDB utilizando Python, procedimientos almacenados y arquitectura Modelo-Vista-Controlador (MVC).

## Dominio
Gestión de clientes, cuentas bancarias, créditos, empleados, sucursales y operaciones financieras, incluyendo jerarquía de entidades (`Persona` -> `Cliente` / `Empleado`), validaciones con excepciones propias y acceso a datos mediante procedimientos almacenados.

## Pasos para crear la base de datos
1. Inicia tu servidor MySQL/MariaDB.
2. Ejecuta en orden los scripts ubicados en la carpeta `sql/`:
   - Script de creación de base de datos y tablas.
   - Script de datos de prueba (mínimo 10 registros en tablas principales).
   - Script de procedimientos almacenados (`sp_ListarClientes`, `sp_ObtenerCliente`, `sp_BuscarClientes`, `sp_InsertarCliente`, `sp_ActualizarCliente`, `sp_EliminarCliente`).
3. Copia `.env.example` como `.env` y completa tus credenciales locales (sin subir `.env` al repositorio).

## Cómo ejecutar la prueba por consola
1. Activa tu entorno virtual e instala dependencias:
   ```bash
   pip install -r requirements.txt