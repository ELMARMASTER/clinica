from abc import ABC, abstractmethod
from domain.core.paciente import Paciente

class PacienteRepository(ABC):

    @abstractmethod
    def crear(self, paciente: Paciente):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def actualizar(self, id: int, paciente: Paciente):
        pass

    @abstractmethod
    def eliminar(self, id: int):
        pass
