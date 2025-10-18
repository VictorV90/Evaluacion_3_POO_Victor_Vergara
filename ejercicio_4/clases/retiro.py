from datetime import datetime
from .suscriptor import Suscriptor
from .materiales import Material

class Retiro:
    def __init__(self, id_retiro: int, suscriptor: Suscriptor, fecha: datetime, material: Material, kg: float):
        
        if not isinstance(suscriptor, Suscriptor):
            raise TypeError("El objeto 'suscriptor' no es una instancia válida de Suscriptor.")
        if not isinstance(material, Material):
            raise TypeError("El objeto 'material' no es una instancia válida de Material.")
        if kg <= 0:
            raise ValueError("Los kilogramos del retiro deben ser un número positivo.")


        self.__id_retiro = id_retiro
        self.__suscriptor = suscriptor
        self.__fecha = fecha
        self.__material = material
        self.__kg = kg
        self.__estado = "registrado" 
        self.__puntos_calculados = 0.0
        self.__historial_eventos = []
        
        detalles_creacion = {
            "id_suscriptor": self.__suscriptor.get_id_suscriptor(),
            "material": self.__material.__class__.__name__,
            "kg": self.__kg,
            "fecha": self.__fecha.strftime("%d-%m-%Y")
        }
        self.__registrar_evento("Registro_retiro:", detalles_creacion)

    def __registrar_evento(self, tipo: str, detalles: dict):
        evento = {
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        }
        self.__historial_eventos.append(evento)

    def calcular_puntos(self) -> float:
        return self.__material.puntos_por_kg() * self.__kg

    def validar(self):
        if self.__estado != "registrado":
            raise PermissionError(f"No se puede validar un retiro en estado '{self.__estado}'.")

        estado_anterior = self.__estado
        self.__estado = "validado"
        self.__puntos_calculados = self.calcular_puntos()
        
        detalles_validacion = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado,
            "puntos_calculados": round(self.__puntos_calculados, 2)
        }
        self.__registrar_evento("Validación_retiro:", detalles_validacion)

    def rechazar(self, motivo: str):
        if self.__estado != "registrado":
            raise PermissionError(f"No se puede rechazar un retiro en estado '{self.__estado}'.")

        estado_anterior = self.__estado
        self.__estado = "rechazado"
        
        detalles_rechazo = {
            "campo_modificado": "estado",
            "valor_anterior": estado_anterior,
            "valor_nuevo": self.__estado,
            "motivo": motivo
        }
        self.__registrar_evento("Rechazo_retiro:", detalles_rechazo)

    def get_id_retiro(self) -> int: return self.__id_retiro
    def get_suscriptor(self) -> Suscriptor: return self.__suscriptor
    def get_fecha(self) -> datetime: return self.__fecha
    def get_material(self) -> Material: return self.__material
    def get_kg(self) -> float: return self.__kg
    def get_estado(self) -> str: return self.__estado
    def get_puntos_calculados(self) -> float: return self.__puntos_calculados
    def get_historial_eventos(self) -> list: return self.__historial_eventos.copy()

    def __str__(self) -> str:
        suscriptor_id = self.__suscriptor.get_id_suscriptor()
        material_nombre = self.__material.__class__.__name__
        fecha_str = self.__fecha.strftime('%d-%m-%Y')
        return (f"[Retiro #{self.__id_retiro}] | Fecha: {fecha_str} | Suscriptor: #{suscriptor_id} | "
                f"{material_nombre} ({self.__kg} kg) | Estado: {self.__estado.upper()}")