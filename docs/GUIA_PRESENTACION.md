# Guía de presentación de MercadoLocal

Esta guía ayuda a preparar una demostración clara de la versión funcional. La exposición puede durar entre seis y ocho minutos. Explica lo que ya funciona y separa con claridad las funciones planeadas para próximas iteraciones.

## Antes de grabar

1. Inicia Docker Desktop y espera a que el motor aparezca como activo.
2. Abre PowerShell en la carpeta del proyecto y ejecuta `docker compose up --build`.
3. Espera a que aparezca `Starting development server at http://0.0.0.0:8000/`.
4. Abre <http://localhost:8000>.
5. Prepara una cuenta de prueba de comerciante, una de cliente y un superusuario para Django Admin.
6. Ten abiertos el repositorio, `core/models.py`, `core/recommendations.py`, `Dockerfile` y `docker-compose.yml`.
7. Si hay más integrantes, acuerden quién habla y asegúrense de que todos aparezcan en el video.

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

### 4:00–5:30 · Explicación técnica

Abre `core/models.py` y explica:

- `User` guarda la cuenta, el rol y los intereses declarados.
- `Store` representa un comercio y pertenece a su usuario propietario.
- `Product` guarda el catálogo y pertenece a un comercio.

Abre `core/recommendations.py` y explica que el recomendador calcula coincidencias entre los intereses y los datos de los productos, excluye productos no disponibles y recurre a los más recientes si no encuentra una coincidencia. Es una recomendación basada en contenido; no llama a una API generativa ni usa un modelo entrenado.

Abre `docker-compose.yml` y `Dockerfile`: Compose ejecuta Django y PostgreSQL en contenedores. Django Admin viene integrado con Django. La aplicación usa SQLite si se inicia directamente con Python y PostgreSQL en Compose.

### 5:30–6:00 · Estado y cierre

“La versión actual implementa registro, inicio de sesión, roles, búsqueda, catálogo, CRUD y recomendaciones iniciales. Pedidos, pagos, domicilios, notificaciones Node.js y el despliegue público quedan como trabajo futuro. El código y los documentos están en el repositorio GitHub del proyecto.”

Muestra el repositorio: <https://github.com/Andrexsa/ProyectoTienda>.

## Respuestas breves para preguntas

**¿Qué significa IA en el proyecto?**

Es un recomendador de contenido que compara los intereses elegidos por el cliente con las categorías y el texto de los productos. La sugerencia se puede explicar por la coincidencia observada. En esta versión no se entrena un modelo ni se conecta un servicio de IA generativa.

**¿Para qué sirve Node.js?**

Se contempla para notificaciones en tiempo real en una iteración futura. El servicio Node.js todavía no hace parte del código funcional de esta versión.

**¿Qué funciones se pueden usar hoy?**

Registro, login, roles, catálogo público, búsqueda, administración de productos por comerciantes, recomendaciones iniciales y Django Admin.

**¿Qué queda pendiente?**

Pedidos, notificaciones, pagos, domicilios y un despliegue público confirmado. La existencia de `render.yaml` prepara configuración, pero no demuestra que el despliegue esté activo.

## Archivos que conviene mostrar

| Tema | Archivo |
|---|---|
| Entidades y relaciones de datos | `core/models.py` |
| Lógica de recomendaciones | `core/recommendations.py` |
| Rutas y operaciones de la web | `core/views.py`, `core/urls.py` |
| Administración | `core/admin.py` |
| Imagen y servicio Django | `Dockerfile` |
| Django más PostgreSQL | `docker-compose.yml` |
| Secuencia de una operación | `diagrams/secuencia_entrega_2.puml` |
| Requisitos y alcance | `docs/SRS_MercadoLocal.md` |
| Cobertura de requisitos | `docs/MATRIZ_TRAZABILIDAD.md` |

## Reglas para la grabación

- No muestres contraseñas, correos reales ni datos personales.
- Usa registros de demostración y un producto descartable para enseñar la eliminación.
- Mantén la terminal de Docker visible solo al inicio, cuando confirma que el servidor está activo.
- Todos los integrantes deben aparecer si así lo exige la entrega.
- Sustituye marcadores y confirma los nombres del equipo antes de publicar el video.
