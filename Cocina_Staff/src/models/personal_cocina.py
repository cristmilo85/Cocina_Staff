from abc import ABC, abstractmethod

class PersonalCocina(ABC):
    def __init__(self, cargo, nombre, codigo, turno):
        self.cargo = cargo
        self.nombre = nombre
        self.codigo = codigo
        self.turno = turno
        self._evaluacion = 0

    @abstractmethod
    def calcular_salario(self):
        pass

    @abstractmethod
    def asignar_tarea(self):
        pass

    def calcular_salario_final(self):
        try:

            base = self.calcular_salario()

            self._evaluacion = int(input("evalue del 1 al 10 su desempeño: "))

        except ValueError:
            print("debes ingresar un numero como evaluacion")    

        if self._evaluacion >= 6:
            return base * 1.3
        return base
       
    def to_dict(self):
        return {
            "tipo": self.__class__.__name__,
            "cargo": self.cargo,
            "nombre": self.nombre,
            "codigo": self.codigo,
            "turno": self.turno
        }
