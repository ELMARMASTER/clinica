from application.ports.doctor_repository import DoctorRepository
from domain.core.doctor import Doctor

class DoctorRepoMemoria(DoctorRepository):

    def __init__(self):
        self.doctores = []

    def crear(self, doctor: Doctor):
        self.doctores.append(doctor)
        return doctor

    def listar(self):
        return self.doctores

    def obtener_por_id(self, id: int):
        for d in self.doctores:
            if d.id == id:
                return d
        return {"mensaje": "Doctor no encontrado"}

    def actualizar(self, id: int, doctor: Doctor):
        for i, d in enumerate(self.doctores):
            if d.id == id:
                self.doctores[i] = doctor
                return doctor
        return {"mensaje": "Doctor no encontrado"}

    def eliminar(self, id: int):
        self.doctores = [d for d in self.doctores if d.id != id]
        return {"mensaje": "Doctor eliminado"}
