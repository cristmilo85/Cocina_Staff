from ..storage.json_storage import JSONStorage

class CocinaService:
    def __init__(self):
        self.storage = JSONStorage()
        self.empleados = self.storage.load()

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        self.storage.save(self.empleados)

    def calcular_nomina(self):
        nomina=[]
        for i in self.empleados:
             pago = 0
             print(f" al empleado {i.nombre} -------")             
             pago = i.calcular_salario_final()
             nomina.append(pago)                      
        return sum(e for e in nomina)  

    def listar(self):       
        return self.empleados
