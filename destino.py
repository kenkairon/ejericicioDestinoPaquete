from typing import List
from tabulate import tabulate

class Destino:
    lista_destinos: List['Destino'] = []

    def __init__(self, idDestino: int, nombre: str, descripcion: str, actividades: str, costo: int):
        self.idDestino = idDestino
        self.nombre = nombre
        self.descripcion = descripcion
        self.actividades = actividades
        self.costo = costo

    # ---------------- METODOS ----------------

    @classmethod
    def agregarDestino(cls, destino):
        cls.lista_destinos.append(destino)
        print("Destino agregado con éxito.\n")

    @classmethod
    def mostrarTodos(cls):
        if not cls.lista_destinos:
            print("No hay destinos.\n")
            return

        print("\n--- LISTA DE DESTINOS ---")

        # Crear tabla
        tabla = [
            [d.idDestino, d.nombre, d.descripcion, d.actividades, d.costo]
            for d in cls.lista_destinos
        ]

        headers = ["ID", "Nombre", "Descripción", "Actividades", "Costo"]

        print(tabulate(tabla, headers=headers, tablefmt="rounded_outline"))
        print()

    @classmethod
    def modificarDestino(cls, idDestino):
        for d in cls.lista_destinos:
            if d.idDestino == idDestino:
                d.nombre = input("Nuevo nombre: ")
                d.descripcion = input("Nueva descripción: ")
                d.actividades = input("Nuevas actividades: ")
                d.costo = int(input("Nuevo costo: "))
                print("Destino modificado con éxito.\n")
                return
        print("Destino no encontrado.\n")

    @classmethod
    def eliminarDestino(cls, idDestino):
        cls.lista_destinos = [d for d in cls.lista_destinos if d.idDestino != idDestino]
        print("Destino eliminado (si existía).\n")

    # ---------------- MENU ----------------
    @classmethod
    def menuDestino(cls):
        while True:
            print("===== MENÚ DESTINO =====")
            print("1. Agregar destino")
            print("2. Mostrar destinos")
            print("3. Modificar destino")
            print("4. Eliminar destino")
            print("0. Salir")
            
            opcion = input("Seleccione opción: ")

            if opcion == "1":
                idD = int(input("ID del destino: "))
                nombre = input("Nombre: ")
                descripcion = input("Descripción: ")
                actividades = input("Actividades: ")
                costo = int(input("Costo: "))

                destino = Destino(idD, nombre, descripcion, actividades, costo)
                cls.agregarDestino(destino)

            elif opcion == "2":
                cls.mostrarTodos()

            elif opcion == "3":
                idD = int(input("ID a modificar: "))
                cls.modificarDestino(idD)

            elif opcion == "4":
                idD = int(input("ID a eliminar: "))
                cls.eliminarDestino(idD)

            elif opcion == "0":
                print("Saliendo del menú Destino...\n")
                break

            else:
                print("Opción inválida\n")
                
if __name__ == "__main__":
    Destino.menuDestino()