# -*- coding: utf-8 -*-
"""
Created on Thu Sep 18 16:49:25 2025

@author: eduar
"""

# gestor.py

# --- Estructura de datos ---
# Lista de diccionarios para almacenar registros
registros = []


# --- Funciones ---
def agregar_registro(nombre, edad, fecha, matricula):
    try:
        edad = int(edad)  # Validar que edad sea un número
        nuevo = {
            "nombre": nombre,
            "edad": edad,
            "fecha": fecha,
            "matricula": matricula
        }
        registros.append(nuevo)
        print("✅ Registro agregado con éxito.")
    except ValueError:
        print("❌ Error: la edad debe ser un número.")


def listar_registros():
    if registros:
        print("\n--- Lista de Registros ---")
        for i, reg in enumerate(registros):
            print(f"{i}. Nombre: {reg['nombre']}, Edad: {reg['edad']}, Fecha: {reg['fecha']}, Matrícula: {reg['matricula']}")
    else:
        print("⚠️ No hay registros aún.")


def buscar_registro(valor):
    encontrados = [reg for reg in registros if reg["nombre"] == valor or reg["matricula"] == valor]
    if encontrados:
        print("\n--- Resultados de la búsqueda ---")
        for reg in encontrados:
            print(f"Nombre: {reg['nombre']}, Edad: {reg['edad']}, Fecha: {reg['fecha']}, Matrícula: {reg['matricula']}")
    else:
        print("❌ No se encontró ningún registro con ese criterio.")


def eliminar_registro(valor):
    try:
        # Si es número, intentar como índice
        if valor.isdigit():
            indice = int(valor)
            eliminado = registros.pop(indice)
            print(f"🗑️ Registro eliminado: {eliminado}")
        else:
            # Si no, eliminar por matrícula
            for reg in registros:
                if reg["matricula"] == valor:
                    registros.remove(reg)
                    print(f"🗑️ Registro con matrícula {valor} eliminado.")
                    return
            print("❌ Matrícula no encontrada.")
    except (IndexError, ValueError):
        print("❌ Índice inválido.")


# --- Menú principal ---
def menu():
    while True:
        print("\n===== GESTOR DE DATOS =====")
        print("1. Agregar registro")
        print("2. Listar registros")
        print("3. Buscar registro")
        print("4. Eliminar registro")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            fecha = input("Fecha (dd/mm/aaaa): ")
            matricula = input("Matrícula: ")
            agregar_registro(nombre, edad, fecha, matricula)

        elif opcion == "2":
            listar_registros()

        elif opcion == "3":
            valor = input("Ingrese nombre o matrícula a buscar: ")
            buscar_registro(valor)

        elif opcion == "4":
            valor = input("Ingrese índice o matrícula a eliminar: ")
            eliminar_registro(valor)

        elif opcion == "5":
            print("👋 Saliendo del gestor. ¡Hasta luego!")
            break

        else:
            print("❌ Opción no válida. Intente de nuevo.")


# --- Ejecución ---
if __name__ == "__main__":
    menu()
