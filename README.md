# Proyecto Homogenizacion Climatica

Aplicacion web para homogenizar datos meteorologicos a intervalos exactos de 5 minutos, almacenar historial de ejecuciones y visualizar resultados.

## Tecnologias utilizadas

- Frontend: React 19 + Vite + Axios + Chart.js
- Backend: FastAPI + Uvicorn + SQLAlchemy (async)
- Base de datos: PostgreSQL 16
- Contenedores: Docker + Docker Compose

## Instalacion de dependencias en local

### Requisitos previos

- Python 3.11+
- Node.js 20+
- npm 10+
- PostgreSQL 16 (si vas a ejecutar sin Docker)

### 1) Backend

Desde la carpeta backend:

Windows (PowerShell):

`python -m venv .venv`

`.\.venv\Scripts\Activate.ps1`

`pip install -r requirements.txt`

Linux/macOS:

`python3 -m venv .venv`

`source .venv/bin/activate`

`pip install -r requirements.txt`

Configura las variables en backend/.env segun tu instancia local de PostgreSQL.

### 2) Frontend

Desde la carpeta frontend:

npm install

## Ejecucion local (sin Docker)

1. Inicia PostgreSQL en local.
2. Inicia backend desde backend:

python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

3. Inicia frontend desde frontend:

npm run dev

Accesos:

- Frontend: http://localhost:5173
- Backend: http://localhost:8000

## Comandos Docker

Todos los comandos se ejecutan desde la raiz del proyecto.

### Linux

Construir imagenes:

`docker compose build`

Levantar contenedores:

`docker compose up -d`

Ver estado:

`docker compose ps`

Ver logs:

`docker compose logs -f`

Detener contenedores:

`docker compose down`

Detener y eliminar volumenes (incluida data de PostgreSQL):

`docker compose down -v`

### Windows 11 (PowerShell)

Construir imagenes:

`docker-compose build`

Levantar contenedores:

`docker-compose up -d`

Ver estado:

`docker-compose ps`

Ver logs:

`docker-compose logs -f`

Detener contenedores:

`docker-compose down`

Detener y eliminar volumenes (incluida data de PostgreSQL):

`docker-compose down -v`

## Contenedores y puertos

- frontend-container: puerto 80
- backend-container: puerto 8000
- db-container: puerto 5432

## Notas

- El volumen postgres_data mantiene la persistencia de datos en PostgreSQL.
- El frontend consume la API bajo la ruta /api.