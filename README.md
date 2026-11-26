# MercadoLocal

MercadoLocal es una aplicación web para que comercios de barrio publiquen sus productos y los clientes consulten el catálogo. La versión actual incluye registro, inicio de sesión, roles de cliente y comerciante, búsqueda, gestión de productos, Django Admin y recomendaciones iniciales basadas en intereses.

## Inicio rápido con Docker

Requisitos: Docker Desktop instalado y en ejecución.

En PowerShell, desde esta carpeta:

```powershell
Copy-Item .env.example .env
docker compose up --build
```

Abre <http://localhost:8000>. Deja esa terminal abierta mientras usas la aplicación. Para detener los contenedores, presiona `Ctrl+C`.

Para entrar a Django Admin, crea primero un superusuario en una segunda ventana de PowerShell:

```powershell
docker compose exec web python manage.py createsuperuser
```

Después inicia sesión en <http://localhost:8000/admin/> con ese usuario. Una cuenta normal registrada desde la tienda no tiene permisos de administrador.

## Inicio local con Python

Requiere Python compatible con Django 6 y pip. Desde la carpeta del proyecto:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

La tienda queda en <http://127.0.0.1:8000> y la administración en <http://127.0.0.1:8000/admin/>. Esta modalidad usa SQLite; Docker Compose usa PostgreSQL.

## Cómo probar la demo

1. En la página de registro, crea una cuenta de comerciante y completa el nombre del comercio.
2. En el panel del comerciante, agrega un producto. Luego edita su precio o disponibilidad.
3. Cierra sesión y crea una cuenta de cliente con categorías de interés.
4. Abre el catálogo para mostrar la búsqueda y las recomendaciones.
5. Opcional: inicia sesión en `/admin/` con el superusuario y muestra usuarios, comercios y productos.

Usa nombres y contraseñas de prueba durante la grabación. No muestres contraseñas ni información personal real.

## Estructura de carpetas

| Carpeta/archivo | Contenido |
|---|---|
| `config/` | Configuración, URLs y puntos de entrada de Django. |
| `core/` | Modelos, vistas, formularios, administración, recomendador, plantillas y estilos. |
| `core/migrations/` | Cambios de esquema de la base de datos. |
| `backlog/` | Historias de usuario iniciales. |
| `diagrams/` | Diagramas UML fuente en PlantUML y sus imágenes renderizadas. |
| `docs/` | SRS actualizado y matriz de trazabilidad. |
| `video/` | Guiones de presentación de las entregas 1 y 2. |
| `Dockerfile`, `docker-compose.yml`, `entrypoint.sh` | Contenedorización y arranque del servicio. |
| `render.yaml` | Configuración de referencia para preparar despliegue en Render. |

## Arquitectura y alcance implementado

- **Django:** autenticación, roles, catálogo, búsqueda, CRUD de productos y administración.
- **IA inicial:** recomendación basada en contenido. Compara intereses del cliente con categorías y texto del producto; muestra productos disponibles y usa recencia si no hay coincidencias. No es un modelo generativo ni uno entrenado externamente.
- **Persistencia:** SQLite al ejecutar Django directamente y PostgreSQL con Docker Compose.
- **Docker:** ejecuta la aplicación y la base de datos en contenedores.
- **Node.js/Socket.IO:** está propuesto en el diseño para notificaciones futuras, pero no está implementado en esta versión.

Los pedidos, pagos, domicilios, notificaciones en tiempo real y publicación efectiva en un hosting quedan fuera de la versión funcional actual. `render.yaml` prepara configuración, pero no significa que exista un sitio desplegado.

## Material para la entrega

- SRS de Entrega 1: `MercadoLocal_Entrega_1_Word.docx`.
- SRS actualizado de Entrega 2: `docs/SRS_MercadoLocal_Entrega_2_final2.docx`.
- SRS en texto: `docs/SRS_MercadoLocal.md`.
- Trazabilidad: `docs/MATRIZ_TRAZABILIDAD.md`.
- Guion y explicación de demo: `video/GUION_VIDEO_2.md`.
- Guía de exposición: `docs/GUIA_PRESENTACION.md`.
- Video 1: `video/GUION_VIDEO_1.md`.

## Equipo

- Andrés Santiago Hincapie Camelo
- Agrega aquí los demás integrantes antes de grabar, si corresponde.
