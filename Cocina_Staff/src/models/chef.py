from .personal_cocina import PersonalCocina

class ChefEjecutivo(PersonalCocina):

    def calcular_salario(self):
        return 6000000

    def asignar_tarea(self):
        return "Supervisar cocina y aprobar platos"
