from datetime import datetime, timedelta
from .servicios import Servicio

class Cita:
    def __init__(self, id_cita: int, cliente: str, estilista: str, inicio: datetime):
        if not cliente or not cliente.strip():
            raise ValueError("El nombre del cliente no puede estar vacío.")
        if not estilista or not estilista.strip():
            raise ValueError("El nombre del estilista no puede estar vacío.")
        if inicio <= datetime.now():
            raise ValueError("La fecha de inicio de la cita debe ser en el futuro.")

        self.__id_cita = id_cita
        self.__cliente = cliente
        self.__estilista = estilista
        self.__inicio = inicio
        self.__duracion_min = 0
        self.__estado = "creada"
        self.__historial_eventos = []

        detalle_creacion = {
            "cliente": self.__cliente,
            "estilista": self.__estilista,
            "inicio": self.__inicio.strftime('%d-%m-%Y %H:%M')
        }
        self.__registrar_evento("CREACION", detalle_creacion)

    def __registrar_evento(self, tipo: str, detalles: dict):
        evento = {
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        }
        self.__historial_eventos.append(evento)

    def asignar_servicio(self, servicio: Servicio):
        if not isinstance(servicio, Servicio):
            raise TypeError("El objeto proporcionado no es un Servicio válido.")
        
        valor_anterior = self.__duracion_min
        self.__duracion_min = servicio.duracion_min()
        
        detalle_servicio = {
            "servicio": servicio.__class__.__name__,
            "campo_modificado": "duracion_min",
            "valor_anterior": valor_anterior,
            "valor_nuevo": self.__duracion_min
        }
        self.__registrar_evento("Servicio_asignado", detalle_servicio)
        print(f"Servicio '{detalle_servicio['servicio']}' asignado. Duración fijada en {self.__duracion_min} min.")

    def confirmar(self, agenda):
        if self.__estado != "creada":
            raise PermissionError(f"No se puede confirmar una cita en estado '{self.__estado}'.")
        if self.__duracion_min == 0:
            raise ValueError("No se puede confirmar una cita sin un servicio asignado.")
        if agenda.existe_conflicto(self):
            raise ValueError(f"Conflicto de horario: la franja {self.get_inicio().strftime('%H:%M')}-{self.fin.strftime('%H:%M')} para el estilista {self.get_estilista()} ya está ocupada.")

        estado_anterior = self.__estado
        self.__estado = "confirmada"
        
        detalle_confirmacion = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado
        }
        self.__registrar_evento("Confirmación", detalle_confirmacion)
        print("Cita confirmada exitosamente.")
        
    def cancelar(self, motivo: str):
        if self.__estado not in ["creada", "confirmada"]:
            raise PermissionError(f"No se puede cancelar una cita que ya está en estado '{self.__estado}'.")
        if not motivo or not motivo.strip():
            raise ValueError("Se debe proporcionar un motivo para la cancelación.")
        
        estado_anterior = self.__estado
        self.__estado = "cancelada"
        
        detalle_cancelacion = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado,
            "motivo": motivo
        }
        self.__registrar_evento("Cancelación", detalle_cancelacion)
        print(f"Cita cancelada. Motivo: {motivo}")

    def get_id_cita(self) -> int: return self.__id_cita
    def get_estilista(self) -> str: return self.__estilista
    def get_inicio(self) -> datetime: return self.__inicio
    def get_duracion_min(self) -> int: return self.__duracion_min
    def get_estado(self) -> str: return self.__estado
    def get_historial_eventos(self) -> list: return self.__historial_eventos.copy()

    @property
    def fin(self) -> datetime:
        if self.__duracion_min > 0:
            return self.__inicio + timedelta(minutes=self.__duracion_min)
        return self.__inicio

    def __str__(self) -> str:
        inicio_str = self.__inicio.strftime('%d-%m-%Y %H:%M')
        fin_str = self.fin.strftime('%H:%M')
        return f"[Cita #{self.__id_cita}] | Estilista: {self.__estilista} | Cliente: {self.__cliente} | Horario: {inicio_str}-{fin_str} | Estado: {self.__estado.upper()}"