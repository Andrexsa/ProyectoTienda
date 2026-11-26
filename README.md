# MercadoLocal

MercadoLocal conecta a clientes con productos de comercios de barrio. La aplicación implementa cuentas con roles, catálogo y CRUD de productos, recomendaciones por contenido y un asistente generativo que consulta el catálogo mediante un microservicio Node.js.

## Iniciar el proyecto

Requisitos: Docker Desktop instalado y activo. En PowerShell, desde esta carpeta:

```powershell
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Para habilitar respuestas generativas, agrega tu propia clave de OpenAI a `OPENAI_API_KEY` dentro de `.env`. No subas ese archivo a GitHub ni compartas la clave en mensajes. Sin clave, el resto del sistema funciona y el asistente informa que no está configurado.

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
3. Abre “Asistente IA”, pregunta por un producto disponible y muestra la respuesta generada a partir de ese catálogo.
4. Muestra Swagger en `/docs`, el endpoint `/api/v1/assistant/recommendations` y la respuesta de `/health`.
5. Muestra `docker-compose.yml` para explicar Django, Node y PostgreSQL.

Usa cuentas y productos de demostración; no muestres claves, contraseñas ni datos personales reales.

## Arquitectura

- **Django:** registro, login, roles, catálogo, búsqueda, CRUD, Django Admin e interfaz del asistente.
- **Node.js:** microservicio HTTP que recibe la solicitud de IA de Django, valida un token interno y llama al proveedor generativo usando `OPENAI_API_KEY`.
- **IA generativa:** OpenAI Responses API recibe la pregunta, los intereses y hasta 40 productos disponibles. El modelo debe responder en español basándose solo en esos datos.
- **Swagger/OpenAPI:** `/docs` publica Swagger UI y `/openapi.json` sirve el contrato OpenAPI. La documentación es pública; la operación de IA requiere token interno.
- **Base de datos:** PostgreSQL en Docker Compose/Render; SQLite si se inicia Django directamente con Python.
- **Docker Compose:** levanta Django, Node y PostgreSQL.

El recomendador por contenido de `core/recommendations.py` sigue funcionando para ordenar productos en la portada. El asistente generativo es una función separada; requiere una clave API válida y puede generar costos según el proveedor y el uso.

## Despliegue

`render.yaml` define Django, el microservicio Node y PostgreSQL. Para que la IA genere respuestas en Render, configura `OPENAI_API_KEY` como secreto en el servicio `mercadolocal-ai-node`. El repositorio tiene que estar conectado a Render y cada servicio debe completar su primer despliegue. Hasta confirmar sus URLs y health checks, no se debe presentar el servicio como publicado.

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
