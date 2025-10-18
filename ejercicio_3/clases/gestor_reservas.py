from datetime import datetime
from typing import List
from .cancha import Cancha
from .reserva import Reserva
from .tarifa import obtener_tarifa_aplicable
from .politica_cancelacion import PoliticaCancelacion

class GestorReservas:
    def __init__(self):
        self.__canchas: List[Cancha] = []
        self.__reservas: List[Reserva] = []
        self.__next_reserva_id = 1

    def agregar_cancha(self, id_cancha: str, nombre: str) -> Cancha:
        nueva_cancha = Cancha(id_cancha, nombre)
        self.__canchas.append(nueva_cancha)
        return nueva_cancha

    def crear_reserva(self, cancha: Cancha, cliente: str, inicio: datetime, fin: datetime) -> Reserva:
        nueva_reserva = Reserva(self.__next_reserva_id, cancha, cliente, inicio, fin)
        self.__next_reserva_id += 1
        self.__reservas.append(nueva_reserva)
        return nueva_reserva

    def confirmar_reserva(self, id_reserva: int):
        reserva = self.__buscar_reserva_por_id(id_reserva)
        if not reserva:
            raise FileNotFoundError(f"No se encontró una reserva con el ID {id_reserva}.")
        
        cancha_reservada = reserva.get_cancha()

        if cancha_reservada.esta_en_mantencion(reserva.get_inicio(), reserva.get_fin()):
            raise ValueError(f"La cancha '{cancha_reservada.get_nombre()}' está en mantención en ese horario.")

        for r_existente in self.__reservas:
            if r_existente.get_id_reserva() == reserva.get_id_reserva():
                continue
            if r_existente.get_cancha().get_id_cancha() != cancha_reservada.get_id_cancha():
                continue
            if r_existente.get_estado() == "cancelada":
                continue
            
            if reserva.get_inicio() < r_existente.get_fin() and r_existente.get_inicio() < reserva.get_fin():
                raise ValueError(f"Conflicto de horario para la cancha '{cancha_reservada.get_nombre()}'.")
        
        tarifa_aplicable = obtener_tarifa_aplicable(reserva.get_inicio())
        calculo = tarifa_aplicable.calcular_importe(reserva.get_inicio(), reserva.get_fin())
        
        reserva.confirmar(calculo["total"], calculo["desglose"])

    def cancelar_reserva(self, id_reserva: int, politica: PoliticaCancelacion):
        reserva = self.__buscar_reserva_por_id(id_reserva)
        if not reserva:
            raise FileNotFoundError(f"No se encontró una reserva con el ID {id_reserva}.")
        
        horas_previas = (reserva.get_inicio() - datetime.now()).total_seconds() / 3600
        penalizacion = politica.calcular_penalizacion(horas_previas, reserva.get_importe())
        
        reserva.cancelar(politica.__class__.__name__, penalizacion)

    def __buscar_reserva_por_id(self, id_reserva: int) -> Reserva | None:
        for r in self.__reservas:
            if r.get_id_reserva() == id_reserva:
                return r
        return None