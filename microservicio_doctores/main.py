from fastapi import FastAPI
from infraestructura.api.doctor_router import router

app = FastAPI(title="Microservicio Doctores")

@app.get("/")
def root():
    return {"mensaje": "Microservicio de Doctores activo"}

app.include_router(router)
