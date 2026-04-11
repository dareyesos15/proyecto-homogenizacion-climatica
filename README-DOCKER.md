# Guía de Docker para Proyecto de Homogenización Climática

## Descripción

Este proyecto utiliza Docker Compose para orquestar tres contenedores:
- **db-container**: PostgreSQL 16 para la base de datos
- **backend-container**: API FastAPI en Python
- **frontend-container**: Frontend React + Nginx

## Requisitos

- Docker (versión 20.10 o superior)
- Docker Compose (versión 1.29 o superior)
- No es necesario tener Node.js, Python o PostgreSQL instalados localmente

## Estructura de Archivos

```
.
├── backend/
│   ├── Dockerfile              # Dockerfile multietapa para FastAPI
│   ├── .env.docker             # Variables de entorno para Docker
│   ├── requirements.txt
│   └── ...
├── frontend/
│   ├── Dockerfile              # Dockerfile con Node.js + Nginx
│   ├── nginx.conf              # Configuración de Nginx
│   ├── package.json
│   └── ...
├── docker-compose.yml          # Orquestación de servicios
└── README-DOCKER.md            # Este archivo
```

## Variables de Entorno

Las credenciales de la base de datos se definen en `docker-compose.yml`:

```yaml
DB_NAME: simac
DB_USER: usuario_simac
DB_PASSWORD: simac
```

Puedes modificarlas creando un archivo `.env` en la raíz del proyecto:

```env
DB_NAME=tu_basedatos
DB_USER=tu_usuario
DB_PASSWORD=tu_password
```

## Uso

### 1. Construir las imágenes

```bash
docker-compose build
```

### 2. Iniciar los servicios

```bash
docker-compose up -d
```

- Backend disponible en: `http://localhost:8000`
- Frontend disponible en: `http://localhost`
- Base de datos en: `localhost:5432`

### 3. Ver logs

```bash
# Todos los servicios
docker-compose logs -f

# Servicio específico
docker-compose logs -f backend-container
docker-compose logs -f frontend-container
docker-compose logs -f db-container
```

### 4. Detener los servicios

```bash
docker-compose down
```

### 5. Detener y eliminar volúmenes (borrar datos de BD)

```bash
docker-compose down -v
```

## Volúmenes

- **postgres_data**: Almacena los datos de PostgreSQL (persistente)
- **backend_cache**: Almacena caché del backend (opcional)

Los datos persisten entre reinicios del contenedor. Para resetear la base de datos, ejecuta:

```bash
docker-compose down -v
docker-compose up -d
```

## Acceso a la Base de Datos

Desde la máquina host:

```bash
psql -h localhost -p 5432 -U usuario_simac -d simac
```

Desde dentro del contenedor de backend:

```python
# El host es: db-container
# El puerto es: 5432 (interno, no necesita mapeo)
DATABASE_URL=postgresql+asyncpg://usuario_simac:simac@db-container:5432/simac
```

## Comunicación entre Contenedores

Los contenedores se comunican a través de la red `app-network`:

- Backend se conecta a BD usando: `db-container:5432`
- Frontend hace proxy a backend usando: `backend-container:8000`

## Health Checks

Todos los servicios incluyen health checks:

```bash
docker-compose ps
```

Verifica el estado (healthy, unhealthy, etc.)

## Construcción Multietapa

### Backend
- **Stage 1 (builder)**: Instala depencias
- **Stage 2 (runtime)**: Imagen final con uvicorn

Ventajas:
- Imagen más pequeña (sin herramientas de compilación)
- Usuario no-root por seguridad
- Health checks integrados

### Frontend
- **Stage 1 (builder)**: Compila con Node.js
- **Stage 2 (runtime)**: Servidor Nginx

Ventajas:
- Solo se incluyen archivos compilados
- Nginx es ligero y rápido
- Gzip y caché configurados
- Proxy a /api hacia backend

## Nginx Configuration

El archivo `frontend/nginx.conf` incluye:

- Proxy inverso para `/api` → backend
- SPA routing (todas las rutas van a index.html)
- Caché para assets estáticos (1 año)
- Gzip compression
- Security headers

## Troubleshooting

### Error: "Cannot connect to db-container"

Asegúrate de que:
1. El contenedor de BD está corriendo: `docker-compose ps`
2. El health check pasó en la BD
3. Usa el nombre de servicio `db-container`, no `localhost`

### El frontend no ve los cambios

Reconstruye las imágenes:
```bash
docker-compose down
docker-compose build --no-cache
docker-compose up -d
```

### Error de permisos con volúmenes

Linux: 
```bash
sudo chown -R 1000:1000 postgres_data/
```

### Ver archivos compilados del frontend

```bash
docker exec frontend-container ls -la /usr/share/nginx/html/
```

## Comandos Útiles

```bash
# Ejecutar comando en contenedor
docker-compose exec backend-container python -c "import sys; print(sys.version)"

# Acceder a shell del contenedor
docker-compose exec backend-container sh
docker-compose exec db-container psql -U usuario_simac -d simac

# Reiniciar servicio específico
docker-compose restart backend-container

# Eliminar contenedores pero mantener volúmenes
docker-compose down

# Actualizar una imagen sin afectar otras
docker-compose up -d --no-deps --build backend-container
```

## Production Considerations

Para producción:

1. Usa variables de entorno seguras para credenciales
2. Configura SSL/TLS en Nginx
3. Usa nombres de host en lugar de localhost
4. Implementa logging centralizado
5. Usa reserves de recursos (CPU, memoria)
6. Configura reintentos y timeouts appropriadamente
7. Usa orchestration tools (Kubernetes, Docker Swarm)

## Licencia

[Tu licencia aquí]
