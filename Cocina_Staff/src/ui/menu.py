from ..services.cocina_service import CocinaService
from ..models.chef import ChefEjecutivo
from ..models.cocinero import Cocinero
from ..models.ayudante import AyudanteCocina
from ..models.limpieza import PersonalLimpieza


class Menu:
    def __init__(self):
        self.service = CocinaService()

    def mostrar(self):
        while True:
            print("\n1. Agregar empleado")
            print("2. Ver empleados")
            print("3. Calcular nómina")
            print("4. Salir")

            op = input("> ")

            if op == "1":
                self.agregar()
            elif op == "2":
                self.listar()
            elif op == "3":
                print("Total nómina:", self.service.calcular_nomina())
            elif op == "4":
                break

    def agregar(self):
        nombre = input("Nombre: ")
        codigo = input("Código: ")
        turno = input("Turno: ")

        cargo = input("Tipo (chef/cocinero/ayudante/limpieza): ")

        if cargo == "chef":
            emp = ChefEjecutivo(cargo, nombre, codigo, turno)
        elif cargo == "cocinero":
            emp = Cocinero(cargo, nombre, codigo, turno)
        elif cargo == "ayudante":
            emp = AyudanteCocina(cargo, nombre, codigo, turno)
        else:
            emp = PersonalLimpieza(cargo, nombre, codigo, turno)

        self.service.agregar_empleado(emp)

    def listar(self):       
        for e in self.service.listar():
            print(f"{e.nombre} - {e.cargo} - {e.asignar_tarea()}")
