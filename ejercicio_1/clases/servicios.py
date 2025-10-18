from abc import ABC, abstractmethod

class Servicio(ABC):
    
    @abstractmethod
    def duracion_min(self) -> int:
        pass
    
class CorteCabello(Servicio):
    
    def duracion_min(self) -> int:
        return 30
    
    
class Coloracion(Servicio):
    
    def duracion_min(self) -> int:
        return 90