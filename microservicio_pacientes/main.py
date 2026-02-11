from fastapi import FastAPI
from infraestructura.api.paciente_router import router

app = FastAPI(title="Microservicio Pacientes")

@app.get("/")
def root():
    return {"mensaje": "Microservicio de Pacientes activo"}

app.include_router(router)
