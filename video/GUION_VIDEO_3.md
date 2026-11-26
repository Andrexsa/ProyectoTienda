# Guion del Video 3 de MercadoLocal

**Duración estimada: 6 minutos. Máximo permitido: 8 minutos.** Sustituye los marcadores del equipo y confirma que OpenAI está configurado antes de grabar la respuesta en vivo.

## 0:00–0:30 · Presentación

“Hola, somos el equipo de MercadoLocal. En esta entrega integramos un microservicio Node.js, su documentación OpenAPI/Swagger y un asistente generativo conectado desde Django.”

Todos los integrantes deben aparecer en el video. Andrés Santiago Hincapie Camelo presenta; agrega los nombres de las demás personas si corresponde.

## 0:30–1:30 · Swagger y endpoints

1. Abre `http://localhost:3000/docs` o la URL pública de Render si ya está desplegada.
2. Muestra la especificación y los métodos documentados:
   - `GET /health`: salud del servicio y estado de configuración de IA.
   - `GET /openapi.json`: contrato OpenAPI 3.1.
   - `POST /api/v1/assistant/recommendations`: endpoint protegido que usa Django.
3. Aclara que la documentación es pública, pero la generación de IA necesita un token interno y no se debe exponer en el navegador.

Frase sugerida: “Swagger describe el contrato que Django y Node usan para comunicarse. Node valida la solicitud antes de enviarla al proveedor generativo.”

## 1:30–2:30 · Comunicación Django → Node

1. En otra pestaña, inicia sesión como cliente y abre “Asistente IA”.
2. Escribe una consulta breve, por ejemplo: “¿Qué puedo comprar para desayunar por menos de 10000 pesos?”.
3. Explica el recorrido: el navegador envía el formulario a Django; Django toma el catálogo disponible y llama a Node con un token interno; Node devuelve la respuesta generada a Django.
4. Abre `core/ai_client.py` para mostrar la llamada servidor a servidor y `core/views.py` para mostrar la ruta de la página.

## 2:30–4:00 · Integración con IA generativa

1. Envía la pregunta y muestra la respuesta real del asistente.
2. Abre `services/recommender-node/server.js` y muestra que Node llama `POST /v1/responses`.
3. Explica que Node envía solo la pregunta, los intereses y hasta 40 productos disponibles. El modelo debe basarse exclusivamente en los campos del catálogo y no inventar precios o tiendas.
4. Señala que `OPENAI_API_KEY` se configura en el entorno de Node y nunca llega al navegador. No la muestres durante la grabación.

Si `/health` muestra `generative_ai_configured: false`, no hay respuesta real para grabar: primero configura una clave válida de OpenAI en `.env` local y reconstruye Compose. No presentes una respuesta escrita manualmente como si la hubiera generado el modelo.

## 4:00–5:00 · Docker Compose

Abre `docker-compose.yml` y muestra los tres servicios: `web` (Django), `node` (microservicio) y `db` (PostgreSQL). Ejecuta:

```powershell
docker compose up --build
```

Muestra las URLs locales: tienda `http://localhost:8000`, Swagger `http://localhost:3000/docs` y health check `http://localhost:3000/health`.

## 5:00–5:30 · Estado del proyecto

“MercadoLocal integra el catálogo Django con un microservicio Node documentado en OpenAPI. La respuesta generativa usa el catálogo disponible. Los pedidos, pagos y domicilios siguen pendientes. El despliegue público depende de completar la activación de Render y configurar la clave de IA.”

Muestra el repositorio: <https://github.com/Andrexsa/ProyectoTienda>.

## Antes de publicar

- Todos los integrantes deben aparecer.
- Verifica que `/health` indique `generative_ai_configured: true` antes de grabar la demo real.
- No muestres claves API, tokens internos, contraseñas ni correos personales.
- Verifica y añade el enlace público de Swagger solo después de confirmar el despliegue.
- Mantén la grabación por debajo de ocho minutos.
