from src.gestor import GestorSoftwareFJ  # Importa el gestor principal del sistema.
from src.servicios import AlquilerEquipo, AsesoriaEspecializada, ReservaSala  # Importa los servicios.


def ejecutar_simulacion():
    # Inicializa el gestor en memoria y el archivo de registro de eventos.
    gestor = GestorSoftwareFJ(ruta_log="registro_eventos.log")
    print("=== INICIO DE SIMULACIÓN SOFTWARE FJ (12 OPERACIONES) ===\n")

    # 1. Registro válido de cliente 1.
    cliente_1 = gestor.registrar_cliente("CLI-01", "Laura Gómez", "laura.gomez@correo.com")

    # 2. Registro válido de cliente 2.
    cliente_2 = gestor.registrar_cliente("CLI-02", "Carlos Ruiz", "carlos.ruiz@correo.com")

    # 3. Intento fallido de registro por correo inválido (dispara ErrorDatoInvalido).
    gestor.registrar_cliente("CLI-03", "Andrés Pérez", "correo_sin_arroba")

    # 4. Registro de servicio de reserva de sala.
    sala_reuniones = gestor.registrar_servicio(
        ReservaSala("SRV-01", "Sala Ejecutiva A", 50000, capacidad_max=12, disponible=True)
    )

    # 5. Registro de servicio de alquiler de equipo.
    proyector_hd = gestor.registrar_servicio(
        AlquilerEquipo("SRV-02", "Proyector Full HD", 35000, tipo_equipo="Audiovisual", disponible=True)
    )

    # 6. Registro de servicio de asesoría técnica no disponible.
    asesoria_ia = gestor.registrar_servicio(
        AsesoriaEspecializada("SRV-03", "Consultoría Cloud", 120000, area_tecnica="Arquitectura", disponible=False)
    )

    # 7. Reserva válida y confirmada con descuento opcional del 10%.
    reserva_1 = gestor.crear_y_procesar_reserva(
        "RES-01", cliente_1, sala_reuniones, cantidad=3, confirmar=True, descuento_pct=10.0
    )

    # 8. Segunda reserva válida y confirmada para cliente 2.
    reserva_2 = gestor.crear_y_procesar_reserva(
        "RES-02", cliente_2, proyector_hd, cantidad=2, confirmar=True, descuento_pct=0.0
    )

    # 9. Intento fallido de reserva sobre servicio no disponible (dispara ErrorServicioNoDisponible).
    gestor.crear_y_procesar_reserva("RES-03", cliente_1, asesoria_ia, cantidad=1, confirmar=True)

    # 10. Intento fallido de reserva con cantidad inválida (dispara ErrorDatoInvalido).
    gestor.crear_y_procesar_reserva("RES-04", cliente_2, sala_reuniones, cantidad=0, confirmar=True)

    # 11. Cancelación válida de la reserva RES-02.
    id_res_2 = reserva_2.id_reserva if reserva_2 else "RES-02"
    gestor.cancelar_reserva(id_res_2)

    # 12. Intento fallido de cancelar una reserva inexistente (dispara ErrorSoftwareFJ).
    gestor.cancelar_reserva("RES-99")

    # Muestra un resumen final de los datos en memoria y del log generado.
    print("\n=== RESUMEN FINAL ===")
    print(f"Clientes registrados: {len(gestor.clientes)}")
    print(f"Servicios registrados: {len(gestor.servicios)}")
    print(f"Reservas activas en memoria: {len(gestor.reservas)}")
    if reserva_1:
        print(f"Detalle {reserva_1.id_reserva}: estado={reserva_1.estado}, total=${reserva_1.costo_total}")
    print(f"Archivo de log generado en: {gestor.ruta_log}")


if __name__ == "__main__":
    # Ejecuta la simulación solo cuando main.py es el archivo principal.
    ejecutar_simulacion()
