from pydantic import BaseModel

class Doctor(BaseModel):
    id: int
    nombre: str
    especialidad: str
