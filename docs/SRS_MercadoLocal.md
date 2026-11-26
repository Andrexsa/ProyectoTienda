# Especificación de Requisitos de Software

## MercadoLocal

**Versión:** 3.0 — Entrega 3
**Autor conocido:** Andrés Santiago Hincapie Camelo  
**Otros integrantes:** [Agregar nombres]  
**Fecha:** 26 de noviembre de 2026  
**Estado:** Núcleo funcional y microservicio implementados; generación en vivo requiere clave del proveedor y despliegue requiere completar la cuenta de hosting

### Actualización de Entrega 3

La versión funcional conserva el núcleo Django de Entrega 2 y añade un microservicio HTTP en Node.js. Django ofrece una página de asistente para clientes y envía la pregunta, los intereses del usuario y hasta 40 productos disponibles al endpoint protegido del microservicio. Node valida un token interno y solicita una respuesta en español al proveedor generativo OpenAI Responses API. La clave `OPENAI_API_KEY` se mantiene únicamente en el entorno del servicio Node; el navegador nunca la recibe.

El contrato OpenAPI 3.1 se entrega en `GET /openapi.json` y Swagger UI en `GET /docs`. El endpoint de salud informa si la clave de IA está configurada. La especificación y la página Swagger son públicas cuando Node se despliega como servicio web, mientras que el endpoint de generación requiere el secreto compartido entre Django y Node.

Docker Compose levanta Django, Node.js y PostgreSQL. `render.yaml` define Django, Node y PostgreSQL en Render y conecta los servicios por la red privada. La preparación de despliegue no significa que los servicios ya estén publicados. Para obtener respuestas reales también hay que configurar una clave de API válida en el microservicio; sin ella, el endpoint informa que la IA generativa no está configurada.

El recomendador por contenido de `core/recommendations.py` continúa siendo una función aparte de la IA generativa. Pedidos, pagos, domicilios y notificaciones en tiempo real no hacen parte de esta versión.

## 1. Propósito y resumen

Este documento define la primera versión de MercadoLocal, una aplicación web que ayuda a clientes a descubrir productos de comercios cercanos y permite a esos comercios publicar su catálogo y gestionar pedidos para recogida. La solución incorpora un recomendador de inteligencia artificial que prioriza productos disponibles y explica por qué los sugiere. El SRS delimita el problema, alcance, actores, requisitos y arquitectura que guiarán el desarrollo del MVP.

## 2. Problema a resolver

Los pequeños comercios de barrio suelen compartir su oferta por canales dispersos o atender únicamente a quienes ya conocen el local. Los clientes, por su parte, tienen dificultades para descubrir qué productos ofrecen los negocios cercanos y confirmar si están disponibles. Esta falta de visibilidad limita las ventas locales y hace que la búsqueda dependa de llamadas, visitas o publicaciones desactualizadas.

## 3. Justificación

Una plataforma común puede centralizar productos, disponibilidad y pedidos sin exigir a cada comercio que construya su propio canal digital. Las recomendaciones personalizadas ayudan a que el cliente encuentre productos relevantes entre varios catálogos. Un piloto acotado permite validar la utilidad del flujo sin abordar pagos ni domicilios, que aumentarían la complejidad operativa.

La IA se usa para ordenar sugerencias a partir de atributos de producto, preferencias explícitas, actividad del usuario y disponibilidad. Cada sugerencia debe incluir un motivo legible, por ejemplo: “Te lo recomendamos porque buscas productos de panadería y este comercio lo tiene disponible”. Si no hay datos suficientes, el sistema muestra productos disponibles populares o recientes. El MVP no requiere entrenar un modelo generativo ni enviar información personal a un proveedor externo.

## 4. Objetivos

### 4.1 Objetivo general

Diseñar e implementar un MVP web que facilite el descubrimiento de productos de comercios de barrio mediante catálogo digital, recomendaciones basadas en IA y gestión básica de pedidos para recogida.

### 4.2 Objetivos específicos

1. Permitir que clientes y comercios creen cuentas y administren sus perfiles.
2. Permitir a los comercios publicar, actualizar y pausar productos y disponibilidad.
3. Permitir a los clientes buscar productos y consultar recomendaciones personalizadas.
4. Permitir crear pedidos para recoger en el establecimiento y consultar su estado.
5. Notificar cambios relevantes de pedido y disponibilidad en tiempo real.
6. Mantener un despliegue de desarrollo reproducible con contenedores Docker.

## 5. Alcance

### 5.1 Alcance objetivo del MVP

- Una zona piloto configurable y comercios registrados por un administrador.
- Registro e inicio de sesión de clientes y comerciantes.
- Perfil comercial con nombre, dirección/zona, horario y descripción.
- Catálogo con nombre, descripción, categoría, precio, imagen opcional y disponibilidad.
- Búsqueda y filtros por categoría, comercio y disponibilidad.
- Recomendaciones personalizadas y explicables.
- Carrito y creación de pedido con recogida en el comercio.
- Estados de pedido: recibido, aceptado, listo para recoger, completado y cancelado.
- Avisos en tiempo real cuando cambia el estado del pedido.
- Panel de administración y registro básico de eventos de recomendación.

Entrega 2 implementa registro, autenticación, roles, catálogo, búsqueda, recomendaciones iniciales y Django Admin. Los pedidos y notificaciones de esta lista siguen siendo requisitos objetivo y todavía no están disponibles en la aplicación.

### 5.2 Fuera del alcance

- Pagos en línea, facturación o manejo de datos de tarjetas.
- Domicilios, optimización de rutas o seguimiento GPS.
- Aplicaciones móviles nativas.
- Integración con inventarios o cajas registradoras existentes.
- Chat entre cliente y comerciante.
- Entrenamiento de modelos con grandes conjuntos de datos externos.
- Garantía de disponibilidad del producto más allá de la última actualización reportada por el comercio.

## 6. Usuarios y actores

| Actor | Descripción | Necesidad principal |
|---|---|---|
| Cliente | Persona que consulta comercios y productos cercanos. | Encontrar productos relevantes y pedirlos para recogerlos. |
| Comerciante | Responsable de un negocio inscrito. | Mantener el catálogo y atender pedidos. |
| Administrador | Responsable de la operación del piloto. | Moderar cuentas y mantener datos básicos de la plataforma. |
| Servicio de recomendación IA | Componente interno que calcula y explica sugerencias. | Ordenar productos elegibles según señales disponibles. |
| Servicio de notificaciones Node.js | Componente de tiempo real. | Distribuir eventos de pedidos y disponibilidad a clientes conectados. |

## 7. Requisitos funcionales

| ID | Requisito | Prioridad |
|---|---|---|
| RF-01 | El sistema permitirá registrar clientes y comerciantes con correo y contraseña. | Alta |
| RF-02 | El sistema permitirá iniciar sesión y cerrar sesión de forma segura. | Alta |
| RF-03 | El comerciante podrá crear y actualizar el perfil de su negocio. | Alta |
| RF-04 | El comerciante podrá crear, editar, pausar y reactivar productos de su catálogo. | Alta |
| RF-05 | Cada producto tendrá nombre, categoría, descripción, precio y estado de disponibilidad. | Alta |
| RF-06 | El cliente podrá buscar productos y filtrar por categoría, comercio y disponibilidad. | Alta |
| RF-07 | El sistema ofrecerá una sección de productos recomendados para el cliente. | Alta |
| RF-08 | El recomendador calculará una puntuación a partir de coincidencia con preferencias, categoría/interacciones recientes y disponibilidad. | Alta |
| RF-09 | Cada recomendación mostrará al menos un motivo basado en señales observables del producto o del usuario. | Media |
| RF-10 | Cuando no exista historial, el recomendador mostrará productos disponibles populares o recientes. | Alta |
| RF-11 | El cliente podrá agregar productos disponibles al carrito y enviar un pedido para recogida. | Alta |
| RF-12 | El comerciante podrá aceptar, rechazar, marcar listo y completar un pedido. | Alta |
| RF-13 | El cliente podrá consultar pedidos activos e historial. | Alta |
| RF-14 | El sistema notificará al cliente conectado los cambios de estado del pedido mediante Node.js y Socket.IO. | Media |
| RF-15 | El sistema verificará disponibilidad y precio vigente antes de aceptar un pedido. | Alta |
| RF-16 | El administrador podrá activar, suspender y revisar cuentas de comercios. | Media |
| RF-17 | El sistema registrará impresiones y selecciones de recomendaciones con identificadores internos para mejorar el ordenamiento. | Media |
| RF-18 | El asistente generará respuestas de compra usando la pregunta del cliente y productos disponibles enviados por Django. | Alta |
| RF-19 | El microservicio publicará el contrato OpenAPI y la interfaz Swagger UI. | Alta |
| RF-20 | La integración Django-Node protegerá la ruta generativa con un token interno y mantendrá la clave del proveedor en Node. | Alta |

## 8. Reglas de negocio

1. Solo un comerciante autenticado puede modificar el catálogo de su propio negocio.
2. Un producto pausado o no disponible no se puede agregar a un pedido.
3. El precio y la disponibilidad se validan de nuevo al confirmar el pedido.
4. El pedido pertenece a un solo comercio para simplificar la recogida del MVP.
5. El comerciante puede cancelar un pedido antes de marcarlo como listo; luego debe contactar al cliente por fuera del sistema en esta primera versión.
6. Las recomendaciones nunca pueden incluir productos no disponibles.
7. El sistema explica recomendaciones usando motivos verificables y no inventa atributos que no estén en el catálogo.
8. La clasificación del recomendador no cambia precios ni oculta el acceso al catálogo completo.

## 9. Requisitos no funcionales

| ID | Requisito medible inicial |
|---|---|
| RNF-01 | La interfaz debe ser adaptable a pantallas de móvil y escritorio para los flujos principales. |
| RNF-02 | En entorno de demostración, el 95 % de consultas de catálogo y recomendaciones debe responder en menos de 2 segundos con hasta 100 comercios y 10.000 productos de prueba. |
| RNF-03 | Las contraseñas se almacenarán mediante el mecanismo seguro de hash provisto por Django; nunca en texto plano. |
| RNF-04 | Las operaciones de catálogo y pedidos requerirán autenticación y autorización por rol y propiedad del recurso. |
| RNF-05 | La comunicación se realizará sobre HTTPS en el despliegue publicado; los secretos se configurarán por variables de entorno. |
| RNF-06 | Los servicios de aplicación y base de datos se podrán iniciar con Docker Compose en un entorno de desarrollo. |
| RNF-07 | El sistema mantendrá consistencia transaccional al crear pedidos y registrar sus productos y precios. |
| RNF-08 | La interfaz ofrecerá mensajes de error comprensibles y formularios accesibles mediante teclado. |
| RNF-09 | El recomendador deberá ofrecer una respuesta de fallback si sus señales no están disponibles, sin impedir consultar o buscar el catálogo. |
| RNF-10 | Las notificaciones en tiempo real serán una mejora de experiencia; el estado canónico se consultará siempre desde la API Django. |

## 10. Casos de uso principales

- **CU-01 Registrarse e iniciar sesión:** cliente o comerciante crea cuenta y accede según su rol.
- **CU-02 Administrar catálogo:** comerciante crea o actualiza productos y disponibilidad.
- **CU-03 Explorar productos:** cliente busca y filtra el catálogo publicado.
- **CU-04 Obtener recomendaciones:** cliente recibe productos disponibles ordenados por el recomendador IA con motivos explicativos.
- **CU-05 Crear pedido para recogida:** cliente confirma un carrito asociado a un solo comercio.
- **CU-06 Gestionar pedido:** comerciante actualiza el estado; el cliente consulta el progreso.
- **CU-07 Administrar comercios:** administrador revisa y activa o suspende cuentas comerciales.

## 11. Diseño de IA

### 11.1 Enfoque inicial

El MVP utilizará un recomendador híbrido sencillo y evaluable: filtros de elegibilidad (comercio activo y producto disponible), similitud de contenido entre preferencias/categorías del cliente y atributos del producto, y una señal de popularidad o recencia. El ordenamiento se podrá expresar como una puntuación normalizada con pesos configurables; esos pesos se calibrarán con datos de prueba y se documentarán antes de la demo.

### 11.2 Entradas y salidas

**Entradas:** preferencias declaradas, categorías/productos consultados o seleccionados, zona piloto y atributos del catálogo (categoría, descripción, precio, comercio y disponibilidad).  
**Salida:** lista ordenada de productos elegibles, puntuación interna y uno o más motivos legibles.

### 11.3 Fallback y evaluación

Si el cliente es nuevo o no hay eventos suficientes, se usa popularidad/recencia dentro de productos disponibles. Para la demostración se verificará que el sistema excluya productos no disponibles, que cambios de preferencia alteren resultados pertinentes y que cada resultado tenga un motivo respaldado por los datos. El recomendador es apoyo a la navegación, no garantía de calidad o disponibilidad física.

## 12. Tecnologías

| Tecnología | Uso previsto |
|---|---|
| Django 6.0.3 | Aplicación web, sesiones, autenticación, validación, permisos y administración. |
| WhiteNoise 6.12.0 | Servir archivos estáticos recolectados en el contenedor de despliegue. |
| Python | Recomendador local por contenido y cliente HTTP de Django hacia Node. |
| Node.js 22 | Microservicio HTTP, validación del token interno, health check y puente a IA generativa. |
| OpenAI Responses API | Generación en español basada en pregunta, preferencias y catálogo disponible; requiere `OPENAI_API_KEY`. |
| OpenAPI 3.1 y Swagger UI | Contrato público en `/openapi.json` e interfaz de documentación en `/docs`. |
| PostgreSQL 16 | Base de datos del entorno Docker y destino de despliegue configurado. |
| SQLite | Base de datos ligera para ejecución local sin Docker. |
| Docker y Docker Compose | Contenedores de Django, Node.js y PostgreSQL para desarrollo reproducible. |
| HTML y CSS | Plantillas adaptables para catálogo, registro, login y panel comercial. |
| Git y GitHub | Control de versiones y repositorio del proyecto. |

## 13. Arquitectura

La interfaz usa plantillas de Django y formularios protegidos por CSRF. Django valida sesión, rol y propiedad del comercio antes de modificar el catálogo. El ORM persiste los datos en SQLite local o PostgreSQL en contenedor. El recomendador de contenido corre dentro de Django. Para el asistente generativo, Django construye un contexto limitado a productos disponibles y llama a Node por la red del contenedor con un token interno. Node valida la solicitud y consulta OpenAI Responses API usando una clave protegida por entorno. La respuesta vuelve a Django para mostrarse al cliente. Node publica el contrato OpenAPI 3.1 y Swagger UI. Si falta la clave del proveedor, el catálogo y el recomendador local siguen disponibles, pero el asistente generativo no puede producir respuestas.

El diagrama de componentes y el de despliegue se encuentran en `diagrams/`. La separación lógica del recomendador permite extraerlo a un servicio independiente en una iteración futura si el volumen lo requiere.

## 14. Datos principales

- **Usuario:** id, nombre de usuario, correo, hash de contraseña, rol cliente/comerciante, intereses y fecha de creación.
- **Comercio:** usuario propietario, nombre, descripción, barrio/zona, estado y fecha de creación.
- **Producto:** comercio, nombre, descripción, categoría, precio, disponibilidad y fechas de creación/actualización.
- **Pedido:** cliente, comercio, estado, subtotal informativo, fecha y notas de recogida.
- **DetallePedido:** pedido, producto, cantidad, precio unitario al momento de confirmar.
- **EventoInteracción:** cliente pseudonimizado, producto, tipo de evento, fecha.

## 15. Supuestos, dependencias y riesgos

- El piloto inicia en una sola zona y con datos de comercios cargados por usuarios o administradores.
- La disponibilidad es reportada por el comercio y puede cambiar entre consulta y recogida.
- La calidad de recomendaciones dependerá de la calidad del catálogo y de las interacciones disponibles.
- Riesgo de pocos datos iniciales: mitigación mediante preferencias explícitas y fallback por popularidad/recencia.
- Riesgo de notificaciones perdidas: la API conserva el estado del pedido y el cliente puede volver a consultarlo.
- Riesgo de alcance excesivo: se excluyen pagos y domicilios del MVP.

## 16. Criterios de aceptación del MVP

1. Un cliente y un comerciante pueden registrarse y autenticarse.
2. Un comerciante puede publicar un producto y cambiar su disponibilidad.
3. El cliente puede encontrar productos mediante búsqueda/filtros y ver recomendaciones con motivos.
4. Un producto no disponible no aparece en recomendaciones ni se puede pedir.
5. El cliente puede crear un pedido de un solo comercio.
6. El comerciante puede actualizar el estado y el cliente puede consultarlo; si están conectados, recibe un aviso en tiempo real.
7. Los servicios se ejecutan en un ambiente reproducible con Docker Compose.
8. La ruta `GET /health` de Node informa el estado y si la IA está configurada.
9. `GET /docs` muestra Swagger UI y `GET /openapi.json` entrega el contrato OpenAPI.
10. Django envía una pregunta y el catálogo disponible al endpoint protegido de Node, y Node solicita una respuesta generativa al proveedor configurado.

## 17. Trazabilidad de entregables

| Entregable | Archivo |
|---|---|
| SRS | `docs/SRS_MercadoLocal.md` |
| UML casos de uso | `diagrams/casos_de_uso.puml` |
| UML componentes | `diagrams/componentes.puml` |
| UML despliegue | `diagrams/despliegue.puml` |
| Backlog inicial | `backlog/BACKLOG.md` |
| Video 1 | `video/GUION_VIDEO_1.md` |
| Aplicación Django Entrega 2 | `core/`, `config/`, `manage.py` |
| Docker | `Dockerfile`, `docker-compose.yml`, `render.yaml` |
| Diagrama de secuencia | `diagrams/secuencia_entrega_2.puml` |
| Matriz de trazabilidad | `docs/MATRIZ_TRAZABILIDAD.md` |
| Video 2 | `video/GUION_VIDEO_2.md` |
| Microservicio Node.js | `services/recommender-node/server.js` |
| Swagger UI y contrato OpenAPI | `/docs` y `/openapi.json` del servicio Node |
| Guion Video 3 | `video/GUION_VIDEO_3.md` |

## 18. Implementación y estado de requisitos de Entrega 2

| Requisito | Implementación actual | Estado |
|---|---|---|
| Registro de cliente/comerciante | Formulario de registro; el comerciante registra su comercio y zona | Implementado |
| Login y logout | Vistas de autenticación de Django | Implementado |
| Roles | Rol en el usuario; panel comercial protegido | Implementado |
| CRUD principal | Crear, editar y eliminar productos; solo dueño del comercio | Implementado |
| Django Admin | Usuarios, comercios y productos registrados | Implementado |
| Catálogo público y búsqueda | Búsqueda por producto, categoría y comercio; filtra disponibilidad | Implementado |
| IA inicial | Coincidencia explicable de intereses, categoría y descripción con fallback | Implementado inicial |
| Dockerfile | Imagen Django ejecutada por Gunicorn con migraciones y estáticos | Implementado |
| PostgreSQL en contenedor | Servicio Postgres 16 en Compose | Configurado |
| Diagrama de secuencia | Registro, autorización y CRUD de producto | Incluido |
| Pedidos y estado de pedidos | No incluidos en este núcleo | Pendiente |
| Notificaciones Node.js | No incluidas en este núcleo | Pendiente |
| Aplicación publicada en hosting | Blueprint de Render preparado; requiere conectar repositorio y completar publicación | Pendiente |
| GitHub remoto | Proyecto local listo para enlazar | Pendiente |

## 19. Implementación y estado de Entrega 3

| Entregable | Implementación actual | Estado |
|---|---|---|
| Microservicio Node.js | HTTP nativo de Node, health check, control de token, límites de solicitud y endpoint de asistente | Implementado |
| Swagger y OpenAPI | Swagger UI en `/docs`; contrato generado en `/openapi.json` | Implementado; público al desplegar Node como servicio web |
| Integración Django → Node | La página del asistente envía la pregunta y productos disponibles a Node con token interno | Implementado |
| IA generativa | Node consulta OpenAI Responses API; la clave se configura solo en Node | Código implementado; operación real requiere una clave válida |
| Docker Compose | Django, Node y PostgreSQL con comprobación de salud y dependencias | Configurado |
| Despliegue | Blueprint con dos servicios web y PostgreSQL | Preparado; aún requiere completar cuenta y despliegue en Render |
| Pedidos y pagos | No implementados | Pendiente |

La matriz de cobertura se mantiene en `docs/MATRIZ_TRAZABILIDAD.md`. El diagrama de secuencia de Django, Node y el proveedor de IA se encuentra en `diagrams/secuencia_entrega_3.puml`; el guion está en `video/GUION_VIDEO_3.md`.
