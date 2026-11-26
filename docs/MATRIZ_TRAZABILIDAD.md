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
| RF-18 Asistente de compra | `core/views.py`, `core/local_assistant.py` | UI `/asistente/` analiza consulta, intereses, catálogo y presupuesto localmente | Implementado sin clave ni saldo de API |
| RF-18b Modo generativo opcional | `core/ai_client.py`, `services/recommender-node/server.js` | UI `/asistente/` → Django → Node → OpenAI Responses API | Opcional; requiere `USE_GENERATIVE_AI=1`, clave válida y saldo disponible |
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
2. Por defecto Django compara términos de búsqueda e intereses con los productos activos, filtra por el presupuesto si se indicó y presenta hasta tres resultados sin salir del servicio local.
3. Si se activa explícitamente `USE_GENERATIVE_AI=1`, Django obtiene hasta 40 productos disponibles y llama a Node con un token interno; Node valida la solicitud y consulta OpenAI.
4. Si el proveedor generativo no está disponible, Django vuelve automáticamente al recomendador local.

El modo local no requiere claves y no envía la búsqueda a proveedores externos. El modo generativo es opcional: requiere `USE_GENERATIVE_AI=1`, una clave API válida en Node y saldo o créditos de API. `/health` únicamente indica si Node recibió una clave; no valida su saldo ni vigencia.
