# Guion del Video 3 de MercadoLocal

**Duración estimada: 6 minutos. Máximo permitido: 8 minutos.** Sustituye los marcadores del equipo. El asistente local funciona sin clave ni saldo; la llamada generativa a OpenAI es opcional.

## 0:00–0:30 · Presentación

“Hola, somos el equipo de MercadoLocal. En esta entrega integramos un microservicio Node.js, documentación OpenAPI/Swagger y un asistente local que recomienda productos del catálogo sin requerir servicios pagos.”

Todos los integrantes deben aparecer en el video. Andrés Santiago Hincapie Camelo presenta; agrega los nombres de las demás personas si corresponde.

## 0:30–1:30 · Swagger y endpoints

1. Abre `http://localhost:3000/docs` o la URL pública de Render si ya está desplegada.
2. Muestra la especificación y los métodos documentados:
   - `GET /health`: salud del servicio y estado de configuración de IA.
   - `GET /openapi.json`: contrato OpenAPI 3.1.
   - `POST /api/v1/assistant/recommendations`: endpoint protegido que usa Django.
3. Aclara que la documentación es pública, pero el endpoint de Node requiere un token interno y no se debe exponer en el navegador.

Frase sugerida: “Swagger describe el contrato del microservicio. Node valida las solicitudes antes de procesarlas; puede conectar con OpenAI cuando se habilita el modo generativo opcional.”

## 1:30–2:30 · Comunicación Django → Node

1. En otra pestaña, inicia sesión como cliente y abre “Asistente IA”.
2. Escribe una consulta breve, por ejemplo: “¿Qué puedo comprar para desayunar por menos de 10000 pesos?”.
3. Explica el modo por defecto: el navegador envía el formulario a Django y el recomendador local compara la consulta con nombres, categorías, intereses y presupuesto del catálogo.
4. Abre `core/local_assistant.py` y `core/views.py` para mostrar la lógica local. La llamada Django→Node sigue disponible si `USE_GENERATIVE_AI=1`.

## 2:30–4:00 · Demostración de recomendaciones inteligentes

1. Pregunta: “Busco tomate por menos de 10000 pesos” y muestra la respuesta calculada desde el catálogo.
2. Explica que el motor normaliza palabras, busca coincidencias de producto/categoría y aplica el presupuesto indicado. Ocurre dentro de Django y no consume saldo externo.
3. Muestra `core/local_assistant.py` y los productos publicados; señala la tienda y el precio que devolvió.
4. Explica que Node puede conectar a OpenAI si se configura `USE_GENERATIVE_AI=1`, una clave válida y saldo. No presentes el modo local como generación de texto.

Si preguntan por IA generativa, muestra `services/recommender-node/server.js` y explica que es una opción. La demo funcional recomendada es el modo local, que no depende de saldo o claves.

## 4:00–5:00 · Docker Compose

Abre `docker-compose.yml` y muestra los tres servicios: `web` (Django), `node` (microservicio) y `db` (PostgreSQL). Ejecuta:

```powershell
docker compose up --build
```

Muestra las URLs locales: tienda `http://localhost:8000`, Swagger `http://localhost:3000/docs` y health check `http://localhost:3000/health`.

## 5:00–5:30 · Estado del proyecto

“MercadoLocal tiene catálogo, recomendaciones locales y un microservicio Node documentado en OpenAPI, con conexión generativa opcional. Los pedidos, pagos y domicilios siguen pendientes. El despliegue público depende de completar la activación de Render.”

Muestra el repositorio: <https://github.com/Andrexsa/ProyectoTienda>.

## Antes de publicar

- Todos los integrantes deben aparecer.
- Para la demo local no necesitas una API key. `/health` solo informa si Node recibió una clave; no valida saldo ni vigencia.
- No muestres claves API, tokens internos, contraseñas ni correos personales.
- Verifica y añade el enlace público de Swagger solo después de confirmar el despliegue.
- Mantén la grabación por debajo de ocho minutos.
