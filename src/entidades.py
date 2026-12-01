from abc import ABC, abstractmethod  # Permite crear clases y métodos abstractos.
from src.excepciones import ErrorDatoInvalido  # Importa la excepción para datos inválidos.


class EntidadBase(ABC):
    # Constructor común que exige un identificador de texto no vacío.
    def __init__(self, id_entidad):
        # Comprueba que id_entidad sea una cadena y no esté vacía.
        if not isinstance(id_entidad, str) or not id_entidad.strip():
            # Lanza la excepción personalizada si falta o no es válido.
            raise ErrorDatoInvalido("El identificador de la entidad es obligatorio.")
        # Guarda el identificador en un atributo protegido (_id_entidad).
        self._id_entidad = id_entidad.strip()

    @property
    def id_entidad(self):
        # Permite leer _id_entidad de forma controlada.
        return self._id_entidad

    @abstractmethod
    def resumen(self):
        # Método abstracto que cada clase hija debe implementar.
        pass


class Cliente(EntidadBase):
    # Inicializa el cliente heredando de EntidadBase.
    def __init__(self, id_cliente, nombre, correo):
        # Valida y asigna id_cliente mediante el constructor de EntidadBase.
        super().__init__(id_cliente)
        # Asigna nombre y correo pasando por sus setters de validación.
        self.nombre = nombre
        self.correo = correo

    @property
    def nombre(self):
        # Devuelve el nombre encapsulado del cliente.
        return self._nombre

    @nombre.setter
    def nombre(self, valor):
        # Valida que el nombre sea texto y tenga al menos 2 caracteres.
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ErrorDatoInvalido("El nombre del cliente debe tener al menos 2 caracteres.")
        # Guarda el nombre limpio sin espacios extra.
        self._nombre = valor.strip()

    @property
    def correo(self):
        # Devuelve el correo encapsulado del cliente.
        return self._correo

    @correo.setter
    def correo(self, valor):
        # Valida que el correo sea texto, tenga '@' y un dominio con punto.
        if not isinstance(valor, str) or "@" not in valor or "." not in valor.split("@")[-1]:
            raise ErrorDatoInvalido("El correo electrónico del cliente no es válido.")
        # Guarda el correo limpio y en minúsculas.
        self._correo = valor.strip().lower()

    def resumen(self):
        # Implementa el método abstracto devolviendo un resumen legible.
        return f"Cliente [{self.id_entidad}]: {self.nombre} ({self.correo})"
