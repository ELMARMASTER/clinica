from pydantic import BaseModel

class Paciente(BaseModel):
    id: int
    nombre: str
    email: str
