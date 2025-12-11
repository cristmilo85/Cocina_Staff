from .personal_cocina import PersonalCocina

class PersonalLimpieza(PersonalCocina):

    def calcular_salario(self):
        return 2000000

    def asignar_tarea(self):
        return "Limpiar áreas asignadas"
