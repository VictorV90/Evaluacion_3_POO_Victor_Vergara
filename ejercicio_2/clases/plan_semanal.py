from datetime import datetime
from typing import List
from .colaborador import Colaborador
from .franja import Franja
from .turno_asignado import TurnoAsignado
from .politica_turno import PoliticaTurno

class PlanSemanal:
    def __init__(self, semana: str, franjas: List[Franja], colaboradores: List[Colaborador]):
        self.__semana = semana
        self.__franjas = franjas
        self.__colaboradores = colaboradores
        self.__turnos_asignados: List[TurnoAsignado] = []
        self.__historial_eventos = []

    def __registrar_evento(self, tipo: str, detalles: dict):
        self.__historial_eventos.append({
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        })

    def generar_plan(self, politica: PoliticaTurno):
        self.__turnos_asignados = politica.asignar(self.__colaboradores, self.__franjas)
        self.__registrar_evento("Generacion_plan", {"politica": politica.__class__.__name__})

    @property
    def cobertura_porcentaje(self) -> float:
        if not self.__franjas:
            return 100.0
        return (len(self.__turnos_asignados) / len(self.__franjas)) * 100

    def mostrar_plan(self):
        print(f"\n--- Plan Semanal ({self.__semana}) ---")
        print(f"Cobertura: {self.cobertura_porcentaje:.2f}%")
        
        turnos_ordenados = sorted(
            self.__turnos_asignados, 
            key=lambda t: (t.get_franja().get_dia(), t.get_franja().get_hora_inicio())
        )
        
        for turno in turnos_ordenados:
            franja = turno.get_franja()
            responsable = turno.get_responsable()
            forzado_str = " (Forzado)" if turno.get_marcado_forzado() else ""
            
            inicio_str = franja.get_hora_inicio().strftime('%H:%M')
            fin_str = franja.get_hora_fin().strftime('%H:%M')

            print(
                f"Día: {franja.get_dia()}, Franja: {inicio_str}-{fin_str} -> "
                f"Responsable: {responsable.get_nombre()}{forzado_str}"
            )