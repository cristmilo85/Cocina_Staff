import json
import os

from ..models.chef import ChefEjecutivo
from ..models.cocinero import Cocinero
from ..models.ayudante import AyudanteCocina
from ..models.limpieza import PersonalLimpieza


class JSONStorage:
    def __init__(self, file="data/personal.json"):
        self.file = file
        os.makedirs("data", exist_ok=True)

    def save(self, empleados):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump([e.to_dict() for e in empleados], f, indent=2)

    def load(self):
        if not os.path.exists(self.file):
            return []

        with open(self.file, "r", encoding="utf-8") as f:
            data = json.load(f)

        empleados = []
        for e in data:
            if e["tipo"] == "ChefEjecutivo":
                empleados.append(ChefEjecutivo(e["cargo"], e["nombre"], e["codigo"], e["turno"]))
            elif e["tipo"] == "Cocinero":
                empleados.append(Cocinero(e["cargo"], e["nombre"], e["codigo"], e["turno"]))
            elif e["tipo"] == "AyudanteCocina":
                empleados.append(AyudanteCocina(e["cargo"], e["nombre"], e["codigo"], e["turno"]))
            elif e["tipo"] == "PersonalLimpieza":
                empleados.append(PersonalLimpieza(e["cargo"], e["nombre"], e["codigo"], e["turno"]))

        return empleados
