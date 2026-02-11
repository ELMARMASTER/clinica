from application.ports.paciente_repository import PacienteRepository
from domain.core.paciente import Paciente

class PacienteRepoMemoria(PacienteRepository):

    def __init__(self):
        self.pacientes = []

    def crear(self, paciente: Paciente):
        self.pacientes.append(paciente)
        return paciente

    def listar(self):
        return self.pacientes

    def obtener_por_id(self, id: int):
        for p in self.pacientes:
            if p.id == id:
                return p
        return {"mensaje": "Paciente no encontrado"}

    def actualizar(self, id: int, paciente: Paciente):
        for i, p in enumerate(self.pacientes):
            if p.id == id:
                self.pacientes[i] = paciente
                return paciente
        return {"mensaje": "Paciente no encontrado"}

    def eliminar(self, id: int):
        self.pacientes = [p for p in self.pacientes if p.id != id]
        return {"mensaje": "Paciente eliminado"}
