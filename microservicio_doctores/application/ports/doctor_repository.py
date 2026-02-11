from abc import ABC, abstractmethod
from domain.core.doctor import Doctor

class DoctorRepository(ABC):

    @abstractmethod
    def crear(self, doctor: Doctor):
        pass

    @abstractmethod
    def listar(self):
        pass

    @abstractmethod
    def actualizar(self, id: int, doctor: Doctor):
        pass

    @abstractmethod
    def eliminar(self, id: int):
        pass
@abstractmethod
def obtener_por_id(self, id: int):
    pass
