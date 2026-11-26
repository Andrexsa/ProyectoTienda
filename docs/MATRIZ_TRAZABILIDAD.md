# Matriz de trazabilidad de requisitos

## Entregas 2 y 3

| Requisito | Implementación | Evidencia | Estado |
|---|---|---|---|
| RF-01 Registro por rol | `core/forms.py`, `core/views.py` | Registro de cliente/comerciante; el comerciante crea su comercio | Implementado |
| RF-02 Login/logout | Autenticación Django | `/ingresar/` y salida POST con CSRF | Implementado |
| RF-03 Perfil de comercio | Modelo `Store` | Nombre y barrio capturados en registro | Parcial: no hay edición posterior del perfil |
| RF-04 CRUD de catálogo | `core/views.py`, panel comercial | Crear, editar, eliminar producto propio | Implementado |
| RF-05 Precio/disponibilidad | `Product`, `ProductForm` | Formularios de alta/edición | Implementado |
| RF-06 Búsqueda pública | `core/views.py` | Búsqueda por producto, categoría o comercio | Implementado |
| RF-07–RF-10 Ranking explicable | `core/recommendations.py` | Coincidencia de intereses/categoría y fallback | Implementado inicial |
| RF-11–RF-13 Pedidos | Sin módulo de pedidos | Requiere una iteración futura | Pendiente |
| RF-14 Notificación Socket.IO | No implementada en Entrega 3 | El Node actual se dedica al asistente de IA | Pendiente |
| RF-16 Django Admin | `core/admin.py` | Usuarios, comercios y productos | Implementado |
| RF-18 Asistente generativo | `core/views.py`, `core/ai_client.py`, `services/recommender-node/server.js` | UI `/asistente/` → Django → Node → OpenAI Responses API | Código implementado; necesita `OPENAI_API_KEY` para responder en vivo |
| RF-19 OpenAPI/Swagger | `/openapi.json`, `/docs` en Node | Swagger UI público; endpoints documentados | Implementado |
| RF-20 Seguridad de integración | `NODE_INTERNAL_TOKEN` en ambos servicios | Node valida token; la clave del proveedor solo existe en Node | Implementado |
| RNF-03 Hash de contraseñas | Django Auth | Hash gestionado por Django | Implementado |
| RNF-04 Roles/propiedad | Vistas del comercio | Acceso limitado al comerciante propietario | Implementado |
| RNF-05 Secretos/hosts | Variables de entorno | `.env` excluido de Git | Implementado inicial |
| RNF-06 Compose | `docker-compose.yml` | Django + Node + PostgreSQL | Configurado; falta comprobar en Docker tras reconstrucción |
| Publicación de Node/Swagger | `render.yaml` | Web service público y documentación en `/docs` | Preparado; requiere cuenta Render activa y despliegue |
| Publicación de Django | `render.yaml` | Web service Django enlazado a PostgreSQL y Node privado | Preparado; requiere cuenta Render activa y despliegue |

## Contrato Node.js

| Método y ruta | Propósito | Acceso |
|---|---|---|
| `GET /health` | Estado del servicio y disponibilidad de IA generativa | Público |
| `GET /openapi.json` | Contrato OpenAPI 3.1 | Público |
| `GET /docs` | Swagger UI | Público |
| `POST /api/v1/assistant/recommendations` | Genera una respuesta basada en pregunta, intereses y productos | Token interno requerido |

## Secuencia cubierta

1. El cliente autenticado envía una pregunta desde `/asistente/`.
2. Django obtiene hasta 40 productos disponibles y prepara el contexto.
3. Django llama a Node con el token interno.
4. Node valida el tamaño, los campos y el token de la solicitud.
5. Node envía pregunta y catálogo a OpenAI Responses API sin almacenar la respuesta (`store: false`).
6. Node devuelve el texto a Django y Django lo presenta al cliente.

La generación real requiere configurar una clave API válida en el contenedor Node o en el servicio Render `mercadolocal-ai-node`. Sin la clave, `/health` responde `generative_ai_configured: false` y el asistente muestra un mensaje de configuración pendiente.
