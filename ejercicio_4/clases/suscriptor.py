from datetime import datetime

class Suscriptor:
    def __init__(self, id_suscriptor: int, direccion: str):
        if not direccion or not direccion.strip():
            raise ValueError("La dirección del suscriptor no puede estar vacía.")

        self.__id_suscriptor = id_suscriptor
        self.__direccion = direccion
        self.__saldo_puntos = 0.0  
        self.__estado = "habilitado"
        self.__historial_eventos = []
        
        
        detalles_creacion = {
            "direccion": self.__direccion,
            "estado_inicial": self.__estado
        }
        self.__registrar_evento("Creación_suscriptor", detalles_creacion)

    def __registrar_evento(self, tipo: str, detalles: dict):
        
        evento = {
            "timestamp": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "tipo": tipo,
            "detalles": detalles
        }
        self.__historial_eventos.append(evento)

    def acreditar_puntos(self, puntos: float, motivo: str):
        if puntos <= 0:
            raise ValueError("La cantidad de puntos a acreditar debe ser positiva.")
        
        saldo_anterior = self.__saldo_puntos
        self.__saldo_puntos += puntos
        
        detalles_acreditacion = {
            "motivo": motivo,
            "puntos_acreditados": puntos,
            "saldo_anterior": saldo_anterior,
            "saldo_nuevo": self.__saldo_puntos
        }
        self.__registrar_evento("Acreditación_puntos:", detalles_acreditacion)
        print(f" Puntos acreditados a suscriptor #{self.__id_suscriptor}. Saldo actual: {self.__saldo_puntos:.2f} pts.")

    def inhabilitar(self, motivo: str):
        if self.__estado == "inhabilitado":
            print(f"¡Aviso!: El suscriptor #{self.__id_suscriptor} ya se encuentra inhabilitado.")
            return
            
        estado_anterior = self.__estado
        self.__estado = "inhabilitado"
        
        detalles = {"motivo": motivo, "estado_anterior": estado_anterior, "estado_nuevo": self.__estado}
        self.__registrar_evento("Cambio_estado:", detalles)


    def get_id_suscriptor(self) -> int:
        return self.__id_suscriptor

    def get_direccion(self) -> str:
        return self.__direccion
        
    def get_saldo_puntos(self) -> float:
        return self.__saldo_puntos
        
    def get_estado(self) -> str:
        return self.__estado

    def get_historial_eventos(self) -> list:
        return self.__historial_eventos.copy()

    def __str__(self) -> str:
        return (f"[Suscriptor #{self.__id_suscriptor}] | Dirección: {self.__direccion} | "
                f"Saldo: {self.__saldo_puntos:.2f} pts | Estado: {self.__estado.upper()}")