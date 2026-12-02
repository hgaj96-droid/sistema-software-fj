class ErrorSoftwareFJ(Exception):
    # Excepción base del sistema Software FJ.
    pass


class ErrorDatoInvalido(ErrorSoftwareFJ):
    # Se lanza cuando un dato de entrada no cumple las reglas básicas.
    pass


class ErrorCalculoCosto(ErrorSoftwareFJ):
    # Se lanza cuando falla el cálculo de tarifas, descuentos o impuestos.
    pass


class ErrorServicioNoDisponible(ErrorSoftwareFJ):
    # Se lanza al intentar reservar un servicio marcado como no disponible.
    pass


class ErrorReserva(ErrorSoftwareFJ):
    # Se lanza cuando ocurre un error de estado o validación en una reserva.
    pass
