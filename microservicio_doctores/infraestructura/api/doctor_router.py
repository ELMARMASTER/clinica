from fastapi import APIRouter
from domain.core.doctor import Doctor
from infraestructura.adapters.doctor_repo_memoria import DoctorRepoMemoria
from application.services.doctor_service import DoctorService

router = APIRouter()
repo = DoctorRepoMemoria()
service = DoctorService(repo)

@router.post("/doctores")
def crear(doctor: Doctor):
    return service.crear_doctor(doctor)

@router.get("/doctores")
def listar():
    return service.listar_doctores()

@router.put("/doctores/{id}")
def actualizar(id: int, doctor: Doctor):
    return service.actualizar_doctor(id, doctor)

@router.delete("/doctores/{id}")
def eliminar(id: int):
    service.eliminar_doctor(id)
    return {"mensaje": "Doctor eliminado"}

@router.get("/doctores/{id}")
def obtener(id: int):
    return service.obtener_doctor(id)
