# MercadoLocal

MercadoLocal conecta a clientes con productos de comercios de barrio. La aplicación implementa cuentas con roles, catálogo y CRUD de productos, recomendaciones locales por contenido y un asistente que funciona sin saldo de API. La conexión generativa OpenAI mediante Node.js queda como modo opcional.

## Iniciar el proyecto

Requisitos: Docker Desktop instalado y activo. En PowerShell, desde esta carpeta:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

El asistente funciona por defecto en **modo local**, sin clave, saldo ni conexión a OpenAI. Analiza el texto de búsqueda, los intereses del cliente, los productos disponibles y un presupuesto indicado. Para activar de forma opcional la respuesta generativa, agrega una clave válida a `OPENAI_API_KEY` y cambia `USE_GENERATIVE_AI=0` por `USE_GENERATIVE_AI=1` en `.env`. La API puede generar cargos. No subas `.env` a GitHub ni compartas la clave.

Inicia los servicios:

```powershell
docker compose up --build
```

Abre la tienda en <http://localhost:8000>, Swagger UI en <http://localhost:3000/docs>, el contrato OpenAPI en <http://localhost:3000/openapi.json> y el estado Node en <http://localhost:3000/health>. Para detener Compose, usa `Ctrl+C`.

Para entrar a Django Admin, en una segunda ventana de PowerShell ejecuta:

```powershell
docker compose exec web python manage.py createsuperuser
```

La cuenta creada desde la tienda es una cuenta normal. Admin requiere el superusuario.

Para llenar el catálogo con un comercio y doce productos de ejemplo, ejecuta en esa segunda ventana:

```powershell
docker compose exec web python manage.py cargar_datos_demo
```

El comando es idempotente: puedes repetirlo y actualizará los productos de demostración sin duplicarlos. El comercio de ejemplo no tiene contraseña de acceso; administra sus productos desde Django Admin o crea tu propio comerciante desde el registro.

## Demo rápida

1. Registra un comerciante y publica un producto desde “Mi comercio”.
2. Crea o usa una cuenta de cliente con intereses y visita el catálogo.
3. Abre “Asistente IA”, pregunta por un producto disponible o un presupuesto y muestra la recomendación local a partir del catálogo. No requiere saldo de API.
4. Muestra Swagger en `/docs`, el endpoint `/api/v1/assistant/recommendations` y la respuesta de `/health`.
5. Muestra `docker-compose.yml` para explicar Django, Node y PostgreSQL.

Usa cuentas y productos de demostración; no muestres claves, contraseñas ni datos personales reales.

## Arquitectura

- **Django:** registro, login, roles, catálogo, búsqueda, CRUD, Django Admin e interfaz del asistente.
- **Recomendación local:** Django busca coincidencias por nombre, categoría, descripción, intereses del cliente y presupuesto; no usa proveedor externo ni consume saldo.
- **Node.js (opcional):** microservicio HTTP con token interno que llama a OpenAI Responses API cuando `USE_GENERATIVE_AI=1` y se configura `OPENAI_API_KEY`.
- **Swagger/OpenAPI:** `/docs` publica Swagger UI y `/openapi.json` sirve el contrato OpenAPI. La documentación es pública; la operación de IA requiere token interno.
- **Base de datos:** PostgreSQL en Docker Compose/Render; SQLite si se inicia Django directamente con Python.
- **Docker Compose:** levanta Django, Node y PostgreSQL.

El recomendador de portada está en `core/recommendations.py`; el asistente local explicable, en `core/local_assistant.py`. Si se activa el modo generativo y el proveedor no responde, el asistente vuelve a recomendaciones locales.

## Despliegue

`render.yaml` define Django, el microservicio Node y PostgreSQL. En Render el asistente local se usa por defecto. Para respuestas generativas, configura `USE_GENERATIVE_AI=true` en Django y `OPENAI_API_KEY` como secreto en el servicio `mercadolocal-ai-node`; la API puede generar cargos. El repositorio debe estar conectado y cada servicio debe completar su primer despliegue antes de compartir URLs públicas.

## Estructura

| Ruta | Contenido |
|---|---|
| `config/` | Configuración del proyecto Django. |
| `core/` | Modelos, vistas, autenticación, interfaz y clientes de recomendación/IA. |
| `services/recommender-node/` | Microservicio Node.js, endpoints HTTP, Swagger y contrato OpenAPI. |
| `diagrams/` | UML PlantUML e imágenes renderizadas. |
| `backlog/` | Historias de usuario iniciales. |
| `docs/` | SRS, trazabilidad y guía para exponer. |
| `video/` | Guiones de las entregas 1, 2 y 3. |
| `Dockerfile`, `docker-compose.yml`, `render.yaml` | Contenedores y preparación del despliegue. |

## Documentos para la entrega

- SRS Word de Entrega 1: `MercadoLocal_Entrega_1_Word.docx`.
- SRS actualizado de Entrega 3: `docs/SRS_MercadoLocal.md`.
- Matriz: `docs/MATRIZ_TRAZABILIDAD.md`.
- Guía para explicar el proyecto: `docs/GUIA_PRESENTACION.md`.
- Guion de video 3: `video/GUION_VIDEO_3.md`.
- Secuencia de integración: `diagrams/secuencia_entrega_3.puml`.

Repositorio: <https://github.com/Andrexsa/ProyectoTienda>.
