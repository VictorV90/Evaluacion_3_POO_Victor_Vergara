from abc import ABC, abstractmethod

class PoliticaCancelacion(ABC):
    @abstractmethod
    def calcular_penalizacion(self, horas_previas: float, importe: float) -> float:
        pass

class CancelacionFlexible(PoliticaCancelacion):
    def calcular_penalizacion(self, horas_previas: float, importe: float) -> float:
        if horas_previas >= 24:
            return 0.0
        return round(importe * 0.20, 2)

class CancelacionEstricta(PoliticaCancelacion):
    def calcular_penalizacion(self, horas_previas: float, importe: float) -> float:
        return round(importe * 0.50, 2)