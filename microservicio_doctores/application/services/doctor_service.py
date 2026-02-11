from application.ports.doctor_repository import DoctorRepository
from domain.core.doctor import Doctor

class DoctorService:

    def __init__(self, repo: DoctorRepository):
        self.repo = repo

    def crear_doctor(self, doctor: Doctor):
        return self.repo.crear(doctor)

    def listar_doctores(self):
        return self.repo.listar()

    def obtener_doctor(self, id: int):
        return self.repo.obtener_por_id(id)

    def actualizar_doctor(self, id: int, doctor: Doctor):
        return self.repo.actualizar(id, doctor)

    def eliminar_doctor(self, id: int):
        self.repo.eliminar(id)
