# Guía de presentación de MercadoLocal

Esta guía ayuda a preparar la demo del núcleo Django y de la integración añadida en Entrega 3. Para Node, Swagger y el asistente local, sigue también `video/GUION_VIDEO_3.md`. La recomendación del asistente funciona sin credenciales; la generación externa queda como modo opcional.

## Antes de grabar

1. Inicia Docker Desktop y espera a que el motor aparezca como activo.
2. Comprueba que `.env` exista. El asistente local es el modo por defecto y no necesita una clave API. No muestres el contenido de `.env`.
3. Abre PowerShell en la carpeta del proyecto y ejecuta `docker compose up --build`.
4. Espera a que Django, Node y PostgreSQL queden activos.
5. Abre <http://localhost:8000>, Swagger en <http://localhost:3000/docs> y <http://localhost:3000/health>.
6. Prepara cuentas de demostración y un superusuario para Django Admin.
7. Ten abiertos `core/models.py`, `core/ai_client.py`, `services/recommender-node/server.js`, `docker-compose.yml` y el repositorio.
8. Si hay más integrantes, acuerden quién habla y asegúrense de que todos aparezcan en el video.

## Recorrido sugerido de seis minutos

### 0:00–0:30 · Presentación

“Hola, somos el equipo de MercadoLocal. Andrés Santiago Hincapie Camelo presenta esta versión. MercadoLocal busca ayudar a los clientes a descubrir productos de comercios cercanos y dar a esos comercios un catálogo digital sencillo.”

Agrega los nombres de los demás integrantes si forman parte del equipo.

### 0:30–1:15 · Problema y propuesta

“Muchos comercios de barrio publican su oferta en canales separados o dependen de que el cliente ya los conozca. MercadoLocal reúne en un catálogo los productos de varios negocios. El cliente puede buscar productos y recibir sugerencias acordes con sus intereses.”

### 1:15–4:00 · Demostración

1. **Catálogo:** muestra la página principal y busca un producto o una categoría.
2. **Registro y roles:** crea o inicia sesión en una cuenta de comerciante. Señala que los clientes y comerciantes tienen flujos distintos.
3. **CRUD:** en el panel del comerciante, crea un producto, modifica un dato y muestra cómo editar o eliminar el registro de prueba. La aplicación limita al comerciante a los productos de su propio negocio.
4. **Recomendaciones:** inicia sesión como cliente y muestra las sugerencias. Si la cuenta tiene intereses definidos, explica una coincidencia visible.
5. **Django Admin:** opcionalmente abre `/admin/` e ingresa con el superusuario. Muestra los registros de usuarios, comercios y productos.

No borres datos reales durante la demo. Si muestras la eliminación, usa un producto temporal creado para ese fin.

### 4:00–5:30 · Explicación técnica de la aplicación

Abre `core/models.py` y explica:

- `User` guarda la cuenta, el rol y los intereses declarados.
- `Store` representa un comercio y pertenece a su usuario propietario.
- `Product` guarda el catálogo y pertenece a un comercio.

Abre `core/recommendations.py` para mostrar el orden de sugerencias de la portada. Después abre `core/local_assistant.py`: el asistente normaliza la pregunta, compara términos con el catálogo y aplica intereses y presupuesto. Si no hay coincidencia, ofrece otras opciones disponibles.

Abre `core/local_assistant.py`: Django compara la pregunta con productos, intereses y presupuesto localmente. La consulta no sale a un proveedor externo ni consume saldo. `core/ai_client.py` conserva la llamada servidor a servidor opcional; con `USE_GENERATIVE_AI=1`, Node usa la clave del proveedor, que nunca llega al navegador. Swagger UI documenta el contrato y el endpoint exige el token interno.

Abre `docker-compose.yml` y ambos Dockerfiles: Compose ejecuta Django, Node y PostgreSQL. Django Admin viene integrado con Django. La aplicación usa SQLite si se inicia Django directamente con Python y PostgreSQL en Compose.

### 5:30–6:00 · Estado y cierre

“La versión actual implementa registro, inicio de sesión, roles, catálogo, CRUD, recomendaciones locales e integración generativa opcional por Node. Swagger está en `/docs`. Pedidos, pagos y domicilios siguen pendientes. El Blueprint de Render prepara el despliegue, que debe confirmarse en la cuenta antes de decir que está publicado.”

Muestra el repositorio: <https://github.com/Andrexsa/ProyectoTienda>.

## Respuestas breves para preguntas

**¿Qué IA implementa el proyecto?**

El asistente por defecto usa recomendación local: compara palabras, categorías, intereses y presupuesto con el catálogo, sin API ni saldo. El modo generativo conectado por Node es opcional y requiere una clave activa y saldo disponible.

**¿Para qué sirve Node.js?**

Es un servicio HTTP que expone el contrato OpenAPI, la página Swagger y el endpoint protegido que llama al proveedor generativo. No implementa Socket.IO en esta versión.

**¿Qué funciones se pueden usar hoy?**

Registro, login, roles, catálogo público, búsqueda, administración de productos por comerciantes, recomendaciones locales, asistente local y Django Admin. La respuesta generativa está disponible como opción con clave y saldo.

**¿Qué queda pendiente?**

Pedidos, pagos y domicilios. También falta completar Render y confirmar los enlaces públicos. La respuesta generativa es una opción y requiere una clave activa y saldo; la demo local ya funciona sin ellos.

## Archivos que conviene mostrar

| Tema | Archivo |
|---|---|
| Entidades y relaciones de datos | `core/models.py` |
| Lógica de recomendaciones | `core/recommendations.py` |
| Llamada de Django a Node | `core/ai_client.py` |
| Endpoint generativo opcional y OpenAPI | `services/recommender-node/server.js` |
| Rutas y operaciones de la web | `core/views.py`, `core/urls.py` |
| Administración | `core/admin.py` |
| Imagen y servicio Django | `Dockerfile` |
| Django más PostgreSQL | `docker-compose.yml` |
| Secuencia de Django → Node → IA | `diagrams/secuencia_entrega_3.puml` |
| Requisitos y alcance | `docs/SRS_MercadoLocal.md` |
| Cobertura de requisitos | `docs/MATRIZ_TRAZABILIDAD.md` |

## Reglas para la grabación

- No muestres contraseñas, correos reales ni datos personales.
- Usa registros de demostración y un producto descartable para enseñar la eliminación.
- Mantén la terminal de Docker visible solo al inicio, cuando confirma que el servidor está activo.
- Todos los integrantes deben aparecer si así lo exige la entrega.
- Sustituye marcadores y confirma los nombres del equipo antes de publicar el video.
- Si `GET /health` muestra `generative_ai_configured: false`, la IA en vivo no está lista para la grabación.
