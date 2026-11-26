# MercadoLocal

Plataforma web para conectar comercios de barrio con clientes cercanos. Los comercios publican productos y disponibilidad; los clientes descubren opciones y realizan pedidos. Un recomendador basado en IA personaliza sugerencias usando preferencias declaradas, interacciones y disponibilidad del catálogo.

## Entrega 1

- [Documento SRS](docs/SRS_MercadoLocal.md)
- [Backlog inicial](backlog/BACKLOG.md)
- [Guion del Video 1](video/GUION_VIDEO_1.md)
- [Casos de uso](diagrams/casos_de_uso.puml)
- [Componentes](diagrams/componentes.puml)
- [Despliegue](diagrams/despliegue.puml)

## Entrega 2 — Aplicación funcional

### Funciones disponibles

- Registro de clientes y comerciantes; inicio y cierre de sesión.
- Roles y permisos: cada comerciante modifica únicamente los productos de su comercio.
- Catálogo público con búsqueda por nombre, categoría o comercio.
- CRUD de productos con precio y disponibilidad.
- Recomendador inicial explicable por intereses/categoría con fallback por recencia.
- Django Admin para usuarios, comercios y productos.
- Diagrama de secuencia y matriz de trazabilidad.

### Ejecutar localmente con Python

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Abre `http://127.0.0.1:8000/`; el administrador está en `/admin/`. SQLite se usa por defecto.

### Ejecutar con Docker Compose

```powershell
Copy-Item .env.example .env
docker compose up --build
```

Abre `http://localhost:8000/`. Compose levanta Django y PostgreSQL. Cambia la contraseña del ejemplo antes de usar una instancia accesible fuera del equipo.

### Publicación inicial

`render.yaml` define un servicio Docker conectado a PostgreSQL. Para publicar, crea el repositorio remoto en GitHub, sube esta rama y conecta el repositorio a Render usando el Blueprint. El proyecto aún no está publicado ni tiene un remoto GitHub enlazado desde este entorno.

### Entregables Entrega 2

- [SRS actualizado Word](docs/SRS_MercadoLocal_Entrega_2_final2.docx)
- [SRS actualizado en texto](docs/SRS_MercadoLocal.md)
- [Matriz de trazabilidad](docs/MATRIZ_TRAZABILIDAD.md)
- [Diagrama de secuencia](diagrams/secuencia_entrega_2.puml)
- [Guion Video 2](video/GUION_VIDEO_2.md)
- Docker: `Dockerfile`, `docker-compose.yml`, `entrypoint.sh`

## Alcance propuesto

MVP académico para una zona piloto. Incluye cuentas de cliente y comercio, catálogo, disponibilidad, recomendaciones explicables y pedidos con recogida en el comercio. No incluye pagos en línea, logística de domicilios ni entrenamiento de modelos con datos externos.

## Arquitectura propuesta

- **Django + Django REST Framework:** API, autenticación, catálogo, pedidos y administración.
- **Motor de recomendación IA en Python:** recomendación basada en contenido y reglas de disponibilidad; usa atributos reales del catálogo y preferencias/interacciones. Devuelve motivos para cada sugerencia y aplica fallback popular cuando no hay historial.
- **Node.js + Socket.IO:** notificaciones en tiempo real de cambios de estado de pedidos y disponibilidad.
- **PostgreSQL:** almacenamiento relacional.
- **Docker Compose:** ejecución local reproducible de Django, Node.js y PostgreSQL.
- **Interfaz web:** plantillas de Django para el MVP; cliente ligero para navegar y operar el sistema.

## Preparación local

El repositorio contiene por ahora los documentos de diseño. El archivo de Compose, el `.env.example` y los servicios ejecutables se agregarán durante la implementación; cuando estén disponibles, se documentará aquí el comando de inicio.

> Esta entrega contiene el diseño y la planificación. Los servicios ejecutables se implementarán en entregas posteriores.

## Equipo

- Andrés Santiago Hincapie Camelo
- [Agregar integrantes restantes]

