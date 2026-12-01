from src.excepciones import ErrorReserva, ErrorServicioNoDisponible  # Excepciones para reservas y disponibilidad.


class Reserva:
    # Inicializa una reserva con cliente, servicio, cantidad y parámetros opcionales de costo.
    def __init__(self, id_reserva, cliente, servicio, cantidad, descuento_pct=0.0, impuesto_pct=0.19):
        # Valida que exista un cliente y un servicio antes de continuar.
        if cliente is None or servicio is None:
            raise ErrorReserva("La reserva requiere un cliente y un servicio válidos.")
        # Verifica que el servicio esté disponible antes de calcular o reservar.
        if not servicio.disponible:
            raise ErrorServicioNoDisponible(f"El servicio '{servicio.nombre}' no está disponible.")
        # Calcula el costo total usando el método con descuento e impuesto opcionales.
        costo_total = servicio.calcular_costo(
            cantidad,
            descuento_pct=descuento_pct,
            impuesto_pct=impuesto_pct,
        )
        # Guarda los datos principales de la reserva.
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.cantidad = cantidad
        self.costo_total = costo_total
        # Toda reserva nueva inicia en estado PENDIENTE.
        self.estado = "PENDIENTE"

    def confirmar(self):
        # Solo permite confirmar reservas que estén en estado PENDIENTE.
        if self.estado != "PENDIENTE":
            raise ErrorReserva(f"No se puede confirmar '{self.id_reserva}' en estado {self.estado}.")
        # Actualiza el estado a CONFIRMADA.
        self.estado = "CONFIRMADA"
        return self.estado

    def cancelar(self):
        # Evita cancelar una reserva que ya fue cancelada previamente.
        if self.estado == "CANCELADA":
            raise ErrorReserva(f"La reserva '{self.id_reserva}' ya está cancelada.")
        # Actualiza el estado a CANCELADA.
        self.estado = "CANCELADA"
        return self.estado
