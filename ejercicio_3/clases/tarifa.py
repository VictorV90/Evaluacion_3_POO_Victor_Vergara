from abc import ABC, abstractmethod
from datetime import datetime, time

class Tarifa(ABC):
    @abstractmethod
    def calcular_importe(self, inicio: datetime, fin: datetime) -> dict:
        pass

class TarifaDiurna(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> dict:
        duracion_min = (fin - inicio).total_seconds() / 60
        total = (duracion_min / 60) * 10000
        return {"total": round(total, 2), "desglose": ["Tarifa_Diurna"]}

class TarifaNocturna(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> dict:
        duracion_min = (fin - inicio).total_seconds() / 60
        total = (duracion_min / 60) * 15000
        return {"total": round(total, 2), "desglose": ["Tarifa_Nocturna"]}

class TarifaFinDeSemana(Tarifa):
    def calcular_importe(self, inicio: datetime, fin: datetime) -> dict:
        duracion_min = (fin - inicio).total_seconds() / 60
        total = (duracion_min / 60) * 20000
        return {"total": round(total, 2), "desglose": ["Tarifa_FinDeSemana"]}

def obtener_tarifa_aplicable(inicio: datetime) -> Tarifa:
    if inicio.weekday() >= 5:
        return TarifaFinDeSemana()
    if time(8, 0) <= inicio.time() < time(20, 0):
        return TarifaDiurna()
    return TarifaNocturna()