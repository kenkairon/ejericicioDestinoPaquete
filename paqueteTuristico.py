from datetime import date
from typing import List
from tabulate import tabulate   # ← IMPORTANTE


class PaqueteTuristico:
    lista_paquetes: List['PaqueteTuristico'] = []

    def __init__(self, idPaquete: int, nombre: str, descripcion: str,
                 fechaInicio: date, fechaFin: date, precioTotal: float,
                 cuposDisponibles: int, estado: str):
        
        self.idPaquete = idPaquete
        self.nombre = nombre
        self.descripcion = descripcion
        self.fechaInicio = fechaInicio
        self.fechaFin = fechaFin
        self.precioTotal = precioTotal
        self.cuposDisponibles = cuposDisponibles
        self.estado = estado

    # ---------------- METODOS ----------------

    @classmethod
    def crearPaquete(cls, paquete):
        cls.lista_paquetes.append(paquete)
        print("Paquete turístico creado.\n")

    @classmethod
    def mostrarPaquetes(cls):
        if not cls.lista_paquetes:
            print("No hay paquetes registrados.\n")
            return

        print("\n--- LISTA DE PAQUETES TURÍSTICOS ---")

        # ░░░ TABLA ░░░
        tabla = [
            [
                p.idPaquete,
                p.nombre,
                p.descripcion,
                p.fechaInicio,
                p.fechaFin,
                f"${p.precioTotal}",
                p.cuposDisponibles,
                p.estado
            ]
            for p in cls.lista_paquetes
        ]

        headers = [
            "ID",
            "Nombre",
            "Descripción",
            "Fecha Inicio",
            "Fecha Fin",
            "Precio Total",
            "Cupos",
            "Estado"
        ]

        print(tabulate(tabla, headers=headers, tablefmt="rounded_outline"))
        print()

    @classmethod
    def modificarPaquete(cls, idPaquete):
        for p in cls.lista_paquetes:
            if p.idPaquete == idPaquete:
                p.nombre = input("Nuevo nombre: ")
                p.descripcion = input("Nueva descripción: ")
                p.precioTotal = float(input("Nuevo precio: "))
                p.cuposDisponibles = int(input("Nuevos cupos: "))
                print("Paquete modificado con éxito.\n")
                return
        print("Paquete no encontrado.\n")

    @classmethod
    def eliminarPaquete(cls, idPaquete):
        cls.lista_paquetes = [p for p in cls.lista_paquetes if p.idPaquete != idPaquete]
        print("Paquete eliminado (si existía).\n")

    @classmethod
    def verificarDisponibilidad(cls, idPaquete, cantidadPersonas):
        for p in cls.lista_paquetes:
            if p.idPaquete == idPaquete:
                return cantidadPersonas <= p.cuposDisponibles
        return False

    # ---------------- MENU ----------------
    @classmethod
    def menuPaquete(cls):
        while True:
            print("===== MENÚ PAQUETE TURÍSTICO =====")
            print("1. Crear paquete")
            print("2. Mostrar paquetes")
            print("3. Modificar paquete")
            print("4. Eliminar paquete")
            print("5. Verificar disponibilidad")
            print("0. Salir")

            opcion = input("Seleccione opción: ")

            if opcion == "1":
                idP = int(input("ID: "))
                nombre = input("Nombre: ")
                descripcion = input("Descripción: ")
                precio = float(input("Precio total: "))
                cupos = int(input("Cupos disponibles: "))
                estado = "Activo"

                paquete = PaqueteTuristico(
                    idPaquete=idP,
                    nombre=nombre,
                    descripcion=descripcion,
                    fechaInicio=date.today(),
                    fechaFin=date.today(),
                    precioTotal=precio,
                    cuposDisponibles=cupos,
                    estado=estado
                )

                cls.crearPaquete(paquete)

            elif opcion == "2":
                cls.mostrarPaquetes()

            elif opcion == "3":
                idP = int(input("ID a modificar: "))
                cls.modificarPaquete(idP)

            elif opcion == "4":
                idP = int(input("ID a eliminar: "))
                cls.eliminarPaquete(idP)

            elif opcion == "5":
                idP = int(input("ID del paquete: "))
                cant = int(input("Cantidad de personas: "))
                if cls.verificarDisponibilidad(idP, cant):
                    print("¡Hay cupos disponibles!\n")
                else:
                    print("No hay suficientes cupos.\n")

            elif opcion == "0":
                print("Saliendo del menú Paquete Turístico...\n")
                break

            else:
                print("Opción inválida\n")


if __name__ == "__main__":
    PaqueteTuristico.menuPaquete()
