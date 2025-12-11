from .personal_cocina import PersonalCocina

class Cocinero(PersonalCocina):

    def calcular_salario(self):
        return 4000000

    def asignar_tarea(self):
        return "Preparar platos principales"
