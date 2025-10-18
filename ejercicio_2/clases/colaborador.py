from datetime import datetime
from typing import List, Dict, Any

class Colaborador:
    def __init__(self, id_colaborador: str, nombre: str, horas_semana_max: int, preferencia: str):
        if not id_colaborador or not id_colaborador.strip():
            raise ValueError("El ID del colaborador no puede estar vacío.")
        if not nombre or not nombre.strip():
            raise ValueError("El nombre del colaborador no puede estar vacío.")
        if horas_semana_max <= 0:
            raise ValueError("Las horas máximas por semana deben ser un número positivo.")
        if preferencia not in ["manana", "tarde", "indistinto"]:
            raise ValueError(f"La preferencia '{preferencia}' no es válida.")

        self.__id_colaborador = id_colaborador
        self.__nombre = nombre
        self.__horas_semana_max = horas_semana_max
        self.__preferencia = preferencia
        self.__no_disponible: List[Dict[str, Any]] = []
        self.__historial_eventos: List[Dict[str, Any]] = []
        
        self.__registrar_evento("Creacion_colaborador", {"nombre": self.__nombre, "horas_max": self.__horas_semana_max})

    def __registrar_evento(self, tipo: str, detalles: dict):
        self.__historial_eventos.append({
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        })

    def agregar_indisponibilidad(self, dia: str, hora_inicio: str, hora_fin: str):
        bloque = {"dia": dia, "inicio": hora_inicio, "fin": hora_fin}
        self.__no_disponible.append(bloque)
        self.__registrar_evento("Actualizacion_disponibilidad", {"bloque_añadido": bloque})

    def get_id_colaborador(self) -> str: return self.__id_colaborador
    def get_nombre(self) -> str: return self.__nombre
    def get_horas_semana_max(self) -> int: return self.__horas_semana_max
    def get_preferencia(self) -> str: return self.__preferencia
    def get_no_disponible(self) -> List[Dict[str, Any]]: return self.__no_disponible.copy()
    def get_historial_eventos(self) -> List[Dict[str, Any]]: return self.__historial_eventos.copy()