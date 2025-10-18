from datetime import datetime
from .franja import Franja
from .colaborador import Colaborador

class TurnoAsignado:
    def __init__(self, franja: Franja, responsable: Colaborador, marcado_forzado: bool = False):
        self.__franja = franja
        self.__responsable = responsable
        self.__marcado_forzado = marcado_forzado
        self.__historial_eventos = []
        
        self.__registrar_evento("Asignacion_turno", {
            "responsable": responsable.get_nombre(),
            "franja": f"{franja.get_dia()} {franja.get_hora_inicio()}-{franja.get_hora_fin()}",
            "forzado": self.__marcado_forzado
        })

    def __registrar_evento(self, tipo: str, detalles: dict):
        self.__historial_eventos.append({
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        })

    @property
    def duracion_horas(self) -> float:
        return self.__franja.duracion_horas

    def get_franja(self) -> Franja: return self.__franja
    def get_responsable(self) -> Colaborador: return self.__responsable
    def get_marcado_forzado(self) -> bool: return self.__marcado_forzado