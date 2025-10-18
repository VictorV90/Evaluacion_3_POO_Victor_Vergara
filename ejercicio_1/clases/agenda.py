from datetime import datetime
from typing import Optional
from .cita import Cita

class Agenda:
    def __init__(self):
        self.__citas = []
        self.__next_id = 1
        

    def agregar_cita(self, cliente: str, estilista: str, inicio: datetime) -> Cita:
        
        id_cita = self.__next_id
        self.__next_id += 1
        
        nueva_cita = Cita(id_cita, cliente, estilista, inicio)
        self.__citas.append(nueva_cita)
        
        print(f"Cita #{id_cita} creada y agregada a la agenda.")
        return nueva_cita


    def buscar_cita_por_id(self, id_cita: int) -> Cita | None:
        for cita in self.__citas:
            if cita.get_id_cita() == id_cita:
                return cita
        return None

    def existe_conflicto(self, cita_a_verificar: Cita) -> bool:
        for cita_existente in self.__citas:
            if cita_existente.get_id_cita() == cita_a_verificar.get_id_cita():
                continue
            
            if cita_existente.get_estilista() != cita_a_verificar.get_estilista():
                continue
            
            if cita_existente.get_estado() == "cancelada":
                continue

            A_inicio = cita_existente.get_inicio()
            A_fin = cita_existente.fin
            B_inicio = cita_a_verificar.get_inicio()
            B_fin = cita_a_verificar.fin

            if A_inicio < B_fin and B_inicio < A_fin:
                print(f"¡Conflicto detectado! La cita propuesta choca con la cita #{cita_existente.get_id_cita()}.")
                return True

        return False

    def mostrar_citas(self, estilista: Optional[str] = None):
        print("\n   Citas en la Agenda   ")
        citas_a_mostrar = self.__citas
        
        if estilista:
            print(f"Filtrando por estilista: {estilista}")
            citas_a_mostrar = [cita for cita in self.__citas if cita.get_estilista() == estilista]
        
        if not citas_a_mostrar:
            print("No hay citas para mostrar.")
            return

        for cita in citas_a_mostrar:
            print(cita)
        print("**************************************\n")