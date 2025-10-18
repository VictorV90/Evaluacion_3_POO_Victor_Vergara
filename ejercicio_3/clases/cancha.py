from datetime import datetime
from typing import List
from .calendario_cancha import CalendarioCancha

class Cancha:
    def __init__(self, id_cancha: str, nombre: str):
        if not id_cancha or not id_cancha.strip():
            raise ValueError("El ID de la cancha no puede estar vacío.")
        if not nombre or not nombre.strip():
            raise ValueError("El nombre de la cancha no puede estar vacío.")

        self.__id_cancha = id_cancha
        self.__nombre = nombre
        self.__calendario = CalendarioCancha()
        self.__historial_eventos = []
        
        self.__registrar_evento("Creacion_cancha", {"nombre": self.__nombre})

    def __registrar_evento(self, tipo: str, detalles: dict):
        self.__historial_eventos.append({
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        })

    def bloquear_mantencion(self, inicio: datetime, fin: datetime):
        self.__calendario.agregar_bloqueo(inicio, fin)
        detalles = {"inicio_bloqueo": inicio.strftime("%d-%m-%y %H:%M"), "fin_bloqueo": fin.strftime("%d-%m-%y %H:%M")}
        self.__registrar_evento("Bloqueo_mantencion", detalles)

    def esta_en_mantencion(self, inicio_reserva: datetime, fin_reserva: datetime) -> bool:
        return self.__calendario.intersecta_mantencion(inicio_reserva, fin_reserva)

    def get_id_cancha(self) -> str: return self.__id_cancha
    def get_nombre(self) -> str: return self.__nombre
    def get_historial_eventos(self) -> List[dict]: return self.__historial_eventos.copy()

    def __str__(self) -> str:
        return f"[Cancha #{self.__id_cancha}] Nombre: {self.__nombre}"