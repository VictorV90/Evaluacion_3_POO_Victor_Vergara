from datetime import datetime
from .suscriptor import Suscriptor
from .retiro import Retiro
from .materiales import Material

class SistemaReciclaje:
    def __init__(self):
        self.__suscriptores = []
        self.__retiros = []
        self.__next_suscriptor_id = 1
        self.__next_retiro_id = 1


    def agregar_suscriptor(self, direccion: str) -> Suscriptor:
        nuevo_suscriptor = Suscriptor(self.__next_suscriptor_id, direccion)
        self.__next_suscriptor_id += 1
        self.__suscriptores.append(nuevo_suscriptor)
        return nuevo_suscriptor

    def registrar_retiro(self, suscriptor: Suscriptor, fecha: datetime, material: Material, kg: float) -> Retiro:
        nuevo_retiro = Retiro(self.__next_retiro_id, suscriptor, fecha, material, kg)
        self.__next_retiro_id += 1
        self.__retiros.append(nuevo_retiro)
        return nuevo_retiro

    def buscar_retiro_por_id(self, id_retiro: int) -> Retiro | None:
        for retiro in self.__retiros:
            if retiro.get_id_retiro() == id_retiro:
                return retiro
        return None


    def validar_retiro(self, id_retiro: int):
        retiro = self.buscar_retiro_por_id(id_retiro)
        
        if not retiro:
            raise FileNotFoundError(f"No se encontró ningún retiro con el ID {id_retiro}.")
        
        suscriptor = retiro.get_suscriptor()
        
        if retiro.get_estado() != "registrado":
            raise PermissionError(f"El retiro #{id_retiro} ya fue procesado (estado: {retiro.get_estado().upper()}).")
            
        if suscriptor.get_estado() != "habilitado":
            retiro.rechazar(f"Suscriptor #{suscriptor.get_id_suscriptor()} no está habilitado.")
            raise PermissionError(f"El retiro #{id_retiro} no puede ser validado porque el suscriptor está inhabilitado.")


        material = retiro.get_material()
        if retiro.get_kg() > material.max_kg_por_bolsa():
            motivo = f"Excede el peso máximo por bolsa ({retiro.get_kg()} kg > {material.max_kg_por_bolsa()} kg)."
            retiro.rechazar(motivo)
            print(f"Retiro #{id_retiro} rechazado: {motivo}")
            return


        retiro.validar()
        puntos_ganados = retiro.get_puntos_calculados()
        suscriptor.acreditar_puntos(puntos_ganados, f"Validación de retiro #{retiro.get_id_retiro()}")
        
        self.__verificar_y_aplicar_bono(suscriptor, retiro.get_fecha())
        print(f"Retiro #{id_retiro} validado exitosamente.")

    def __verificar_y_aplicar_bono(self, suscriptor: Suscriptor, fecha_retiro_actual: datetime):
        ano_actual, semana_actual, _ = fecha_retiro_actual.isocalendar()
        
        retiros_validados_en_semana = 0
        for r in self.__retiros:
            if r.get_suscriptor().get_id_suscriptor() == suscriptor.get_id_suscriptor() and r.get_estado() == "validado":
                ano_retiro, semana_retiro, _ = r.get_fecha().isocalendar()
                if ano_retiro == ano_actual and semana_retiro == semana_actual:
                    retiros_validados_en_semana += 1
        
        if retiros_validados_en_semana >= 3:
            bono_ya_otorgado = False
            for evento in suscriptor.get_historial_eventos():
                if evento["tipo"] == "Acreditación_puntos" and "Bono semanal" in evento["detalles"].get("motivo", ""):
                    timestamp_bono = datetime.strptime(evento["timestamp"], "%d-%m-%Y %H:%M:%S")
                    _, semana_bono, _ = timestamp_bono.isocalendar()
                    if semana_bono == semana_actual:
                        bono_ya_otorgado = True
                        break
            
            if not bono_ya_otorgado:
                suscriptor.acreditar_puntos(10.0, "Bono semanal por 3 o más retiros validados.")
                print(f"¡Bono semanal de 10 puntos aplicado al suscriptor #{suscriptor.get_id_suscriptor()}!")