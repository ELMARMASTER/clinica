# Clínica: microservicios de doctores y pacientes

Dos microservicios independientes en **FastAPI**, cada uno con arquitectura hexagonal (domain / application / infraestructura).

| Servicio | Carpeta |
|---|---|
| Microservicio Doctores | `microservicio_doctores/` |
| Microservicio Pacientes | `microservicio_pacientes/` |

## Cómo correrlo

En cada carpeta de servicio:

```bash
python -m venv venv
source venv/bin/activate        # en Windows: venv\Scripts\activate
pip install fastapi uvicorn
uvicorn main:app --reload --port 8001   # usa otro puerto para el segundo servicio
```

Documentación interactiva en `http://localhost:<puerto>/docs`.
