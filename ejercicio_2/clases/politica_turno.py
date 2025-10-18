from abc import ABC, abstractmethod
from typing import List
from .colaborador import Colaborador
from .franja import Franja
from .turno_asignado import TurnoAsignado

class PoliticaTurno(ABC):
    @abstractmethod
    def asignar(self, colaboradores: List[Colaborador], franjas: List[Franja]) -> List[TurnoAsignado]:
        pass

class TurnoFlexible(PoliticaTurno):
    def asignar(self, colaboradores: List[Colaborador], franjas: List[Franja]) -> List[TurnoAsignado]:
        turnos_asignados = []
        horas_por_colaborador = {c.get_id_colaborador(): 0.0 for c in colaboradores}

        for franja in sorted(franjas, key=lambda f: (f.get_dia(), f.get_hora_inicio())):
            preferencia_franja = "manana" if franja.get_hora_inicio().hour < 14 else "tarde"
            
            candidatos_ideales = [
                c for c in colaboradores 
                if c.get_preferencia() in [preferencia_franja, "indistinto"]
            ]
            
            candidatos_disponibles = candidatos_ideales if candidatos_ideales else colaboradores

            candidatos_ordenados = sorted(
                candidatos_disponibles,
                key=lambda c: horas_por_colaborador[c.get_id_colaborador()]
            )

            responsable_encontrado = None
            for candidato in candidatos_ordenados:
                horas_proyectadas = horas_por_colaborador[candidato.get_id_colaborador()] + franja.duracion_horas
                if horas_proyectadas <= candidato.get_horas_semana_max():
                    responsable_encontrado = candidato
                    break

            if responsable_encontrado:
                es_forzado = responsable_encontrado.get_preferencia() not in [preferencia_franja, "indistinto"]
                
                nuevo_turno = TurnoAsignado(franja, responsable_encontrado, marcado_forzado=es_forzado)
                turnos_asignados.append(nuevo_turno)
                
                horas_por_colaborador[responsable_encontrado.get_id_colaborador()] += franja.duracion_horas
            else:
                inicio_str = franja.get_hora_inicio().strftime('%H:%M')
                fin_str = franja.get_hora_fin().strftime('%H:%M')
                print(f"ADVERTENCIA: No se pudo asignar a nadie para la franja {franja.get_dia()} de {inicio_str} a {fin_str}")
                
        return turnos_asignados