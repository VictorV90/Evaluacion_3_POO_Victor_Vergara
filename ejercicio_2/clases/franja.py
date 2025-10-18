from datetime import datetime, time

class Franja:
    def __init__(self, dia: str, hora_inicio: str, hora_fin: str):
        self.__dia = dia
        self.__hora_inicio = time.fromisoformat(hora_inicio)
        self.__hora_fin = time.fromisoformat(hora_fin)

        if self.__hora_inicio >= self.__hora_fin:
            raise ValueError("La hora de inicio debe ser anterior a la hora de fin.")

    @property
    def duracion_horas(self) -> float:
        delta = datetime.combine(datetime.min, self.__hora_fin) - datetime.combine(datetime.min, self.__hora_inicio)
        return delta.total_seconds() / 3600

    def get_dia(self) -> str: return self.__dia
    def get_hora_inicio(self) -> time: return self.__hora_inicio
    def get_hora_fin(self) -> time: return self.__hora_fin