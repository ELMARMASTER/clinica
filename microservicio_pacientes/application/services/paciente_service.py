from application.ports.paciente_repository import PacienteRepository
from domain.core.paciente import Paciente

class PacienteService:

    def __init__(self, repo: PacienteRepository):
        self.repo = repo

    def crear_paciente(self, paciente: Paciente):
        return self.repo.crear(paciente)

    def listar_pacientes(self):
        return self.repo.listar()

    def obtener_paciente(self, id: int):
        return self.repo.obtener_por_id(id)

    def actualizar_paciente(self, id: int, paciente: Paciente):
        return self.repo.actualizar(id, paciente)

    def eliminar_paciente(self, id: int):
        return self.repo.eliminar(id)
