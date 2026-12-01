from src.entidades import Cliente  # Importa la clase Cliente.
from src.excepciones import ErrorSoftwareFJ  # Importa la excepción base del sistema.
from src.logs_sistema import escribir_log  # Importa la función para registrar en log.
from src.reserva import Reserva  # Importa la clase Reserva.


class GestorSoftwareFJ:
    # Gestiona clientes, servicios y reservas en memoria y registra eventos/errores en log.
    def __init__(self, ruta_log="registro_eventos.log"):
        # Guarda la ruta del archivo de logs.
        self.ruta_log = ruta_log
        # Listas en memoria (sin base de datos).
        self.clientes = []
        self.servicios = []
        self.reservas = []

    def registrar_cliente(self, id_cliente, nombre, correo):
        # Crea y guarda un cliente usando try/except/else/finally.
        try:
            cliente = Cliente(id_cliente, nombre, correo)
        except ErrorSoftwareFJ as err:
            # Registra el error en el archivo de log y continúa sin detenerse.
            escribir_log(self.ruta_log, "ERROR", f"Registro cliente fallido ({id_cliente}): {err}")
            print(f"[FALLO] Cliente '{id_cliente}' no registrado: {err}")
            return None
        else:
            # Solo se ejecuta si no hubo excepciones en el bloque try.
            self.clientes.append(cliente)
            escribir_log(self.ruta_log, "INFO", f"Cliente registrado: {cliente.resumen()}")
            print(f"[OK] {cliente.resumen()}")
            return cliente
        finally:
            # Se ejecuta siempre al finalizar el intento.
            escribir_log(self.ruta_log, "DEBUG", f"Fin de intento de registro de cliente '{id_cliente}'.")

    def registrar_servicio(self, servicio):
        # Valida y agrega un servicio a la lista interna.
        try:
            if servicio is None:
                raise ErrorSoftwareFJ("El servicio no puede ser nulo.")
        except ErrorSoftwareFJ as err:
            escribir_log(self.ruta_log, "ERROR", f"Registro servicio fallido: {err}")
            print(f"[FALLO] Servicio no registrado: {err}")
            return None
        else:
            self.servicios.append(servicio)
            escribir_log(self.ruta_log, "INFO", f"Servicio registrado: {servicio.describir()}")
            print(f"[OK] {servicio.describir()}")
            return servicio
        finally:
            escribir_log(self.ruta_log, "DEBUG", "Fin de intento de registro de servicio.")

    def crear_y_procesar_reserva(self, id_reserva, cliente, servicio, cantidad, confirmar=True, descuento_pct=0.0):
        # Crea y procesa una reserva controlando errores con try/except/else/finally.
        try:
            reserva = Reserva(id_reserva, cliente, servicio, cantidad, descuento_pct=descuento_pct)
            if confirmar:
                reserva.confirmar()
        except ErrorSoftwareFJ as err:
            escribir_log(self.ruta_log, "ERROR", f"Reserva '{id_reserva}' fallida: {err}")
            print(f"[FALLO] Reserva '{id_reserva}' rechazada: {err}")
            return None
        else:
            self.reservas.append(reserva)
            escribir_log(
                self.ruta_log,
                "INFO",
                f"Reserva '{reserva.id_reserva}' ({reserva.estado}) - Cliente: {cliente.nombre} - Total: ${reserva.costo_total}",
            )
            print(f"[OK] Reserva '{reserva.id_reserva}' [{reserva.estado}] - Total: ${reserva.costo_total}")
            return reserva
        finally:
            escribir_log(self.ruta_log, "DEBUG", f"Fin de procesamiento de reserva '{id_reserva}'.")

    def cancelar_reserva(self, id_reserva):
        # Busca una reserva por ID e intenta cancelarla.
        try:
            encontrada = next((r for r in self.reservas if r.id_reserva == id_reserva), None)
            if encontrada is None:
                raise ErrorSoftwareFJ(f"No existe la reserva '{id_reserva}'.")
            encontrada.cancelar()
        except ErrorSoftwareFJ as err:
            escribir_log(self.ruta_log, "ERROR", f"Cancelación fallida ({id_reserva}): {err}")
            print(f"[FALLO] No se pudo cancelar '{id_reserva}': {err}")
            return False
        else:
            escribir_log(self.ruta_log, "INFO", f"Reserva '{id_reserva}' cancelada.")
            print(f"[OK] Reserva '{id_reserva}' cancelada.")
            return True
        finally:
            escribir_log(self.ruta_log, "DEBUG", f"Fin de intento de cancelación de '{id_reserva}'.")
