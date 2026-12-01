from abc import ABC, abstractmethod  # Permite crear clases y métodos abstractos.
from src.excepciones import ErrorCalculoCosto, ErrorDatoInvalido  # Excepciones del dominio.


class Servicio(ABC):
    # Constructor común para todos los servicios de Software FJ.
    def __init__(self, codigo, nombre, tarifa_base, disponible=True):
        # Valida que el código y el nombre sean texto no vacío.
        if not isinstance(codigo, str) or not codigo.strip():
            raise ErrorDatoInvalido("El código del servicio es obligatorio.")
        if not isinstance(nombre, str) or not nombre.strip():
            raise ErrorDatoInvalido("El nombre del servicio es obligatorio.")
        try:
            # Convierte la tarifa base a número flotante y encadena si falla.
            tarifa_num = float(tarifa_base)
        except (TypeError, ValueError) as exc:
            raise ErrorCalculoCosto("La tarifa base debe ser un número válido.") from exc
        # Verifica que la tarifa base no sea negativa.
        if tarifa_num < 0:
            raise ErrorCalculoCosto("La tarifa base no puede ser negativa.")
        # Asigna los atributos del servicio.
        self.codigo = codigo.strip()
        self.nombre = nombre.strip()
        self.tarifa_base = tarifa_num
        self.disponible = bool(disponible)

    @abstractmethod
    def validar_parametros(self, cantidad):
        # Cada servicio valida la cantidad o duración recibida.
        pass

    @abstractmethod
    def describir(self):
        # Cada servicio devuelve su propia descripción.
        pass

    @abstractmethod
    def _calcular_subtotal(self, cantidad):
        # Cada servicio calcula su subtotal según su tipo.
        pass

    def calcular_costo(self, cantidad, descuento_pct=0.0, impuesto_pct=0.19):
        # Método con parámetros opcionales para aplicar descuento e impuesto.
        try:
            # Valida los parámetros propios del servicio.
            self.validar_parametros(cantidad)
            # Convierte descuento e impuesto a flotante.
            desc = float(descuento_pct)
            imp = float(impuesto_pct)
        except (TypeError, ValueError) as exc:
            # Encadena el error dentro de ErrorCalculoCosto.
            raise ErrorCalculoCosto("Parámetros numéricos inválidos en el cálculo de costo.") from exc
        # Verifica que el descuento esté entre 0 y 100 y el impuesto no sea negativo.
        if desc < 0 or desc > 100:
            raise ErrorCalculoCosto("El porcentaje de descuento debe estar entre 0 y 100.")
        if imp < 0:
            raise ErrorCalculoCosto("El porcentaje de impuesto no puede ser negativo.")
        # Calcula el subtotal según el servicio.
        subtotal = self._calcular_subtotal(cantidad)
        # Aplica el descuento y luego el impuesto.
        con_descuento = subtotal * (1 - (desc / 100.0))
        total = con_descuento * (1 + (imp / 100.0))
        # Devuelve el total redondeado a dos decimales.
        return round(total, 2)


class ReservaSala(Servicio):
    # Servicio especializado para reservar salas (cantidad = horas).
    def __init__(self, codigo, nombre, tarifa_base, capacidad_max, disponible=True):
        # Llama al constructor de Servicio.
        super().__init__(codigo, nombre, tarifa_base, disponible)
        # Guarda la capacidad máxima de personas.
        self.capacidad_max = capacidad_max

    def validar_parametros(self, cantidad):
        # Exige un número entero positivo de horas.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ErrorDatoInvalido("Las horas de reserva de sala deben ser un entero mayor a 0.")

    def describir(self):
        # Describe la sala y su capacidad.
        return f"Reserva de sala '{self.nombre}' (Capacidad: {self.capacidad_max} personas)"

    def _calcular_subtotal(self, cantidad):
        # Multiplica la tarifa por hora por la cantidad de horas.
        return self.tarifa_base * cantidad


class AlquilerEquipo(Servicio):
    # Servicio especializado para alquilar equipos (cantidad = días).
    def __init__(self, codigo, nombre, tarifa_base, tipo_equipo, disponible=True):
        # Llama al constructor de Servicio.
        super().__init__(codigo, nombre, tarifa_base, disponible)
        # Guarda el tipo de equipo.
        self.tipo_equipo = tipo_equipo

    def validar_parametros(self, cantidad):
        # Exige un número entero positivo de días.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ErrorDatoInvalido("Los días de alquiler de equipo deben ser un entero mayor a 0.")

    def describir(self):
        # Describe el equipo en alquiler.
        return f"Alquiler de equipo '{self.nombre}' (Tipo: {self.tipo_equipo})"

    def _calcular_subtotal(self, cantidad):
        # Multiplica la tarifa diaria por la cantidad de días.
        return self.tarifa_base * cantidad


class AsesoriaEspecializada(Servicio):
    # Servicio especializado para asesorías técnicas (cantidad = sesiones).
    def __init__(self, codigo, nombre, tarifa_base, area_tecnica, disponible=True):
        # Llama al constructor de Servicio.
        super().__init__(codigo, nombre, tarifa_base, disponible)
        # Guarda el área técnica de la asesoría.
        self.area_tecnica = area_tecnica

    def validar_parametros(self, cantidad):
        # Exige un número entero positivo de sesiones.
        if not isinstance(cantidad, int) or isinstance(cantidad, bool) or cantidad <= 0:
            raise ErrorDatoInvalido("Las sesiones de asesoría deben ser un entero mayor a 0.")

    def describir(self):
        # Describe la asesoría especializada.
        return f"Asesoría especializada '{self.nombre}' (Área: {self.area_tecnica})"

    def _calcular_subtotal(self, cantidad):
        # Multiplica la tarifa por sesión por el número de sesiones.
        return self.tarifa_base * cantidad
