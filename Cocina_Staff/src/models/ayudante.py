from .personal_cocina import PersonalCocina

class AyudanteCocina(PersonalCocina):

    def calcular_salario(self):
        return 2000000

    def asignar_tarea(self):
        return "Apoyar al cocinero"
