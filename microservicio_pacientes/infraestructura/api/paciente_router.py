from fastapi import APIRouter
from domain.core.paciente import Paciente
from infraestructura.adapters.paciente_repo_memoria import PacienteRepoMemoria
from application.services.paciente_service import PacienteService

router = APIRouter()
repo = PacienteRepoMemoria()
service = PacienteService(repo)

@router.post("/pacientes")
def crear(paciente: Paciente):
    return service.crear_paciente(paciente)

@router.get("/pacientes")
def listar():
    return service.listar_pacientes()

@router.put("/pacientes/{id}")
def actualizar(id: int, paciente: Paciente):
    return service.actualizar_paciente(id, paciente)

@router.delete("/pacientes/{id}")
def eliminar(id: int):
    service.eliminar_paciente(id)
    return {"mensaje": "Paciente eliminado"}


@router.get("/pacientes/{id}")
def obtener(id: int):
    return service.obtener_paciente(id)
