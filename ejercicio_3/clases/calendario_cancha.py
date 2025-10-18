from datetime import datetime
from typing import List, Dict

class CalendarioCancha:
    def __init__(self):
        self.__mantencion: List[Dict[str, datetime]] = []

    def agregar_bloqueo(self, inicio: datetime, fin: datetime):
        if inicio >= fin:
            raise ValueError("El inicio del bloqueo debe ser anterior al fin.")
        
        for bloque in self.__mantencion:
            if inicio < bloque["fin"] and bloque["inicio"] < fin:
                raise ValueError("El nuevo bloqueo se solapa con uno existente.")
        
        self.__mantencion.append({"inicio": inicio, "fin": fin})

    def intersecta_mantencion(self, inicio_reserva: datetime, fin_reserva: datetime) -> bool:
        for bloque in self.__mantencion:
            if inicio_reserva < bloque["fin"] and bloque["inicio"] < fin_reserva:
                return True
        return False