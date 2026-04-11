"""
Aplicación principal de la API de Homogenización Climática.
Proporciona endpoints para procesar datos cincominutales y consultar historial.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importar routers
from routers import homogenize, history
from db.database import init_db

# Crear instancia de FastAPI
app = FastAPI(
    title="API de Homogenización Cincominutal",
    description="Servicio para transformar datos de estaciones meteorológicas a intervalos exactos de 5 minutos.",
    version="1.0.0"
)

# Configurar CORS (Cross-Origin Resource Sharing)
# En desarrollo, permitir solicitudes desde el frontend (Vite en puerto 5173)
# En producción con Docker, el frontend estará en el mismo origen a través de Nginx
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite dev server
        "http://localhost:3000",   # Alternativa React común
        "http://localhost",        # Producción con Docker
        "http://127.0.0.1",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir routers
app.include_router(homogenize.router, prefix="/api", tags=["Homogenización"])
app.include_router(history.router, prefix="/api", tags=["Historial"])


@app.on_event("startup")
async def on_startup():
    await init_db()


@app.get("/", tags=["Root"])
async def root():
    """
    Ruta de bienvenida para verificar que la API está en línea.
    """
    return {
        "message": "API de Homogenización Cincominutal - SIMAC",
        "docs": "/docs",
        "endpoints": {
            "homogenize": "/api/homogenize",
            "history": "/api/history"
        }
    }