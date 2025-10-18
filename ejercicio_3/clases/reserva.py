from datetime import datetime
from .cancha import Cancha

class Reserva:
    def __init__(self, id_reserva: int, cancha: Cancha, cliente: str, inicio: datetime, fin: datetime):
        if not isinstance(cancha, Cancha):
            raise TypeError("El objeto 'cancha' no es una instancia válida de Cancha.")
        if not cliente or not cliente.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")
        if inicio >= fin:
            raise ValueError("La fecha de inicio debe ser anterior a la fecha de fin.")

        self.__id_reserva = id_reserva
        self.__cancha = cancha
        self.__cliente = cliente
        self.__inicio = inicio
        self.__fin = fin
        self.__estado = "creada"
        self.__importe = 0.0
        self.__desglose_tarifa = []
        self.__historial_eventos = []
        
        detalles = {"cliente": self.__cliente, "id_cancha": self.__cancha.get_id_cancha()}
        self.__registrar_evento("Creacion_reserva", detalles)

    def __registrar_evento(self, tipo: str, detalles: dict):
        self.__historial_eventos.append({
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        })

    def confirmar(self, importe_calculado: float, desglose: list):
        if self.__estado != "creada":
            raise PermissionError(f"Solo se puede confirmar una reserva en estado 'creada'.")
        
        estado_anterior = self.__estado
        self.__estado = "confirmada"
        self.__importe = importe_calculado
        self.__desglose_tarifa = desglose

        detalles = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado,
            "importe_fijado": self.__importe
        }
        self.__registrar_evento("Confirmacion_reserva", detalles)

    def cancelar(self, politica_nombre: str, penalizacion: float):
        if self.__estado not in ["creada", "confirmada"]:
            raise PermissionError(f"No se puede cancelar una reserva en estado '{self.__estado}'.")

        estado_anterior = self.__estado
        self.__estado = "cancelada"

        detalles = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado,
            "politica_aplicada": politica_nombre,
            "penalizacion_calculada": penalizacion
        }
        self.__registrar_evento("Cancelacion_reserva", detalles)

    def get_id_reserva(self) -> int: return self.__id_reserva
    def get_cancha(self) -> Cancha: return self.__cancha
    def get_cliente(self) -> str: return self.__cliente
    def get_inicio(self) -> datetime: return self.__inicio
    def get_fin(self) -> datetime: return self.__fin
    def get_estado(self) -> str: return self.__estado
    def get_importe(self) -> float: return self.__importe