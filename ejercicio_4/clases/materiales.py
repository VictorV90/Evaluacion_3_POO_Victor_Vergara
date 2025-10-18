from abc import ABC, abstractmethod

class Material(ABC):
    
    @abstractmethod
    def puntos_por_kg(self) -> float:
        pass
        
    @abstractmethod
    def max_kg_por_bolsa(self) -> float:
        pass


class Plastico(Material):
    def puntos_por_kg(self) -> float:
        return 15.0

    def max_kg_por_bolsa(self) -> float:
        return 8.0
    

class Vidrio(Material):
    def puntos_por_kg(self) -> float:
        return 5.0

    def max_kg_por_bolsa(self) -> float:
        return 5.0


class PapelCarton(Material):
    def puntos_por_kg(self) -> float:
        return 10.0

    def max_kg_por_bolsa(self) -> float:
        return 12.0