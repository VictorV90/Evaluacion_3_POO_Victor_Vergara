# Pruebas de ejecución de código.


from datetime import datetime, timedelta

# Importes para el ejercicio 1
from ejercicio_1.clases.agenda import Agenda
from ejercicio_1.clases.servicios import CorteCabello, Coloracion

# Importes para el ejercicio 2
from ejercicio_2.clases.plan_semanal import PlanSemanal
from ejercicio_2.clases.colaborador import Colaborador
from ejercicio_2.clases.franja import Franja
from ejercicio_2.clases.politica_turno import TurnoFlexible

# Importes para el ejercicio 3
from ejercicio_3.clases.gestor_reservas import GestorReservas
from ejercicio_3.clases.politica_cancelacion import CancelacionFlexible, CancelacionEstricta

# Importes para el ejercicio 4
from ejercicio_4.clases.sistema_reciclaje import SistemaReciclaje
from ejercicio_4.clases.materiales import Plastico, Vidrio, PapelCarton



#-------------- Pruebas para el ejercicio 1----------------------

def pruebas_ejercicio_1():
    print("\n" + "="*50)
    print("Iniciando pruebas del ejercicio 1 - Agenda de peluquería.")
    print("="*50)
    
    mi_agenda = Agenda()
    servicio_corte = CorteCabello()
    servicio_color = Coloracion()

    print("\n--- 1: Creando una cita válida (Cita n°1) ---")
    try:
        fecha_cita1 = datetime.now().replace(hour=10, minute=0, second=0, microsecond=0) + timedelta(days=1)
        cita1 = mi_agenda.agregar_cita(cliente="Victor Vergara", estilista="Patricia", inicio=fecha_cita1)
        print(cita1)
    except ValueError as e:
        print(f"Error al crear la cita: {e}")

    print("\n--- 2: Asignando servicio y confirmando la Cita n°1 ---")
    try:
        cita_a_confirmar = mi_agenda.buscar_cita_por_id(1)
        if cita_a_confirmar:
            cita_a_confirmar.asignar_servicio(servicio_corte)
            cita_a_confirmar.confirmar(mi_agenda)
            print(cita_a_confirmar)
    except (ValueError, PermissionError) as e:
        print(f"Error al confirmar: {e}")

    print("\n--- 3: Intentando crear una cita con conflicto ---")
    try:
        fecha_conflicto = datetime.now().replace(hour=10, minute=15, second=0, microsecond=0) + timedelta(days=1)
        cita_conflicto = mi_agenda.agregar_cita(cliente="Laura Gómez", estilista="Patricia", inicio=fecha_conflicto)
        cita_conflicto.asignar_servicio(servicio_color)
        print("Intentando confirmar la cita con conflicto...")
        cita_conflicto.confirmar(mi_agenda)
    except ValueError as e:
        print(f"éxito de la prueba: El sistema detectó el conflicto correctamente.")
        print(f"   Mensaje de error recibido: '{e}'")
    except Exception as e:
        print(f"Error inesperado: {e}")

    print("\n--- 6: Verificando la Auditoría Detallada de la Cita #1 ---")
    cita_auditada = mi_agenda.buscar_cita_por_id(1)
    if cita_auditada:
        print(f"Historial de eventos para la Cita #{cita_auditada.get_id_cita()}:")
        for evento in cita_auditada.get_historial_eventos():
            print(f"   - {evento}")
    
    print("\n" + "="*50)
    print("Prueba del Ejercicio 1 finalizada.")
    print("="*50)


#-------------- Pruebas para el ejercicio 2----------------------



def pruebas_ejercicio_2():
    print("\n" + "="*50)
    print("Iniciando pruebas del ejercicio 2 - Turnos para cafetería.")
    print("="*50)
    
    try:
        colaboradores = [
            Colaborador("C01", "Ana", 20, "manana"),
            Colaborador("C02", "Luis", 30, "tarde"),
            Colaborador("C03", "Marta", 40, "indistinto")
        ]

        franjas = [
            Franja("Lunes", "08:00", "12:00"),
            Franja("Lunes", "12:00", "16:00"),
            Franja("Martes", "09:00", "13:00"),
            Franja("Miercoles", "14:00", "18:00")
        ]

        plan = PlanSemanal("Semana 42", franjas, colaboradores)
        politica = TurnoFlexible()

        print("\n--- Generando plan de turnos con política flexible ---")
        plan.generar_plan(politica)
        plan.mostrar_plan()

    except Exception as e:
        print(f"Se produjo un error durante la prueba del Ejercicio 2: {e}")

    print("\n" + "="*50)
    print("Prueba del Ejercicio 2 finalizada.")
    print("="*50)



#-------------- Pruebas para el ejercicio 3 ----------------------


def pruebas_ejercicio_3():
    print("\n" + "="*50)
    print("Iniciando pruebas del ejercicio 3 - Canchas Vecinales.")
    print("="*50)

    try:
        gestor = GestorReservas()
        politica_flex = CancelacionFlexible()
        
        cancha_tenis = gestor.agregar_cancha("T01", "Cancha de Tenis 1")
        print(f"\nCancha creada: {cancha_tenis}")

        print("\n--- 1: Creando y confirmando una reserva válida ---")
        reserva1 = gestor.crear_reserva(cancha_tenis, "Juan Diaz", datetime(2025, 12, 1, 10, 0), datetime(2025, 12, 1, 11, 30))
        gestor.confirmar_reserva(reserva1.get_id_reserva())
        print(f"Reserva #{reserva1.get_id_reserva()} confirmada. Importe: ${reserva1.get_importe():.2f}")

        print("\n--- 2: Intentando confirmar una reserva con conflicto de horario ---")
        try:
            reserva_conflicto = gestor.crear_reserva(cancha_tenis, "Ana Soto", datetime(2025, 12, 1, 11, 0), datetime(2025, 12, 1, 12, 0))
            gestor.confirmar_reserva(reserva_conflicto.get_id_reserva())
        except ValueError as e:
            print(f"éxito de la prueba: El sistema detectó el conflicto de horario correctamente.")
            print(f"   Mensaje de error recibido: '{e}'")

        print("\n--- 3: Bloqueando cancha por mantención e intentando reservar ---")
        try:
            cancha_tenis.bloquear_mantencion(datetime(2025, 12, 2, 14, 0), datetime(2025, 12, 2, 16, 0))
            print("Bloque de mantención añadido a la cancha de tenis.")
            reserva_mantencion = gestor.crear_reserva(cancha_tenis, "Pedro Lara", datetime(2025, 12, 2, 15, 0), datetime(2025, 12, 2, 16, 0))
            gestor.confirmar_reserva(reserva_mantencion.get_id_reserva())
        except ValueError as e:
            print(f"éxito de la prueba: El sistema detectó el conflicto de mantención correctamente.")
            print(f"   Mensaje de error recibido: '{e}'")

        print("\n--- 4: Probando la cancelación de reserva ---")
        gestor.cancelar_reserva(reserva1.get_id_reserva(), politica_flex)
        print(f"Reserva #{reserva1.get_id_reserva()} cancelada. Nuevo estado: {reserva1.get_estado().upper()}")

    except Exception as e:
        print(f"Se produjo un error durante la prueba del Ejercicio 3: {e}")
    
    print("\n" + "="*50)
    print("Prueba del Ejercicio 3 finalizada.")
    print("="*50)



#-------------- Pruebas para el ejercicio 4----------------------



def pruebas_ejercicio_4():
    print("\n" + "="*50)
    print("Iniciando pruebas del ejercicio 4 - Reciclaje domiciliario.")
    print("="*50)
    
    sistema = SistemaReciclaje()
    mat_plastico = Plastico()
    mat_vidrio = Vidrio()
    mat_papel = PapelCarton()
    
    suscriptor1 = sistema.agregar_suscriptor("Av. Siempreviva 742")
    print(f"\nSuscriptor creado: {suscriptor1}")

    print("\n--- 1: Registrando y validando retiros para el bono ---")
    hoy = datetime.now()
    try:
        retiro1 = sistema.registrar_retiro(suscriptor1, hoy - timedelta(days=2), mat_plastico, 5.0)
        sistema.validar_retiro(retiro1.get_id_retiro())
        retiro2 = sistema.registrar_retiro(suscriptor1, hoy - timedelta(days=1), mat_vidrio, 4.0)
        sistema.validar_retiro(retiro2.get_id_retiro())
        retiro3 = sistema.registrar_retiro(suscriptor1, hoy, mat_papel, 10.0)
        sistema.validar_retiro(retiro3.get_id_retiro())
    except (ValueError, PermissionError, FileNotFoundError) as e:
        print(f"Error inesperado durante la validación: {e}")

    print(f"\nEstado del suscriptor después de 3 retiros: {suscriptor1}")

    print("\n--- 2: Intentando validar un retiro con sobrepeso ---")
    try:
        retiro_sobrepeso = sistema.registrar_retiro(suscriptor1, hoy + timedelta(days=1), mat_vidrio, 7.5)
        print(f"Retiro registrado: {retiro_sobrepeso}")
        sistema.validar_retiro(retiro_sobrepeso.get_id_retiro())
    except Exception as e:
        print(f"Error inesperado al validar retiro con sobrepeso: {e}")

    print("\n--- 3: Verificando el historial de auditoría del suscriptor ---")
    print(f"Historial de eventos para el Suscriptor #{suscriptor1.get_id_suscriptor()}:")
    for evento in suscriptor1.get_historial_eventos():
        print(f"   - {evento}")

    print("\n" + "="*50)
    print("Prueba del Ejercicio 4 finalizada.")
    print("="*50)


#--------------función principal ----------------------

def main():
    """
    Función principal que ejecuta las pruebas para todos los ejercicios.
    """
    pruebas_ejercicio_1()
    
    print("\n" * 3)
    
    pruebas_ejercicio_2()
    
    print("\n" * 3)
    
    pruebas_ejercicio_3()
    
    print("\n" * 3)
    
    pruebas_ejercicio_4()

# --- Punto de entrada principal---
if __name__ == "__main__":
    main()
    print("\nPruebas finalizadas.")