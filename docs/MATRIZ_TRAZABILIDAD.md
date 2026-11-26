# Matriz de trazabilidad de requisitos

| Requisito | Implementación | Evidencia funcional | Estado |
|---|---|---|---|
| RF-01 Registro por rol | `core/forms.py`, `core/views.py` | Registro cliente/comerciante; alta del comercio al registrarse | Implementado |
| RF-02 Login y logout | Vistas de autenticación Django | `/ingresar/`, botón Salir con POST y CSRF | Implementado |
| RF-03 Perfil de comercio | Modelo `Store` | Nombre y barrio capturados al registrarse | Parcial: edición posterior |
| RF-04 CRUD catálogo | Vistas create/edit/delete y panel | `/comercio/` y formularios de producto | Implementado |
| RF-05 Precio y disponibilidad | Modelo y `ProductForm` | Crear producto, editar disponibilidad | Implementado |
| RF-06 Búsqueda pública | Vista de inicio | Buscar por nombre, categoría y comercio | Implementado |
| RF-07 Recomendaciones | `core/recommendations.py` | Sección para cliente autenticado | Implementado inicial |
| RF-08 Ranking por intereses | Recomendador de contenido | Coincidencia de intereses con categoría/texto y disponibilidad | Implementado inicial |
| RF-09 Motivo de sugerencia | Recomendador | Mensaje verificable por coincidencia o fallback | Implementado |
| RF-10 Fallback sin historial | Recomendador | Productos disponibles por recencia | Implementado |
| RF-11 a RF-13 Pedidos | No incluidos en esta iteración | Backlog para siguiente corte | Pendiente |
| RF-14 Eventos Node.js | No incluidos en este núcleo | Backlog para siguiente corte | Pendiente |
| RF-16 Administración | `core/admin.py` | `/admin/`: usuarios, comercios y productos | Implementado |
| RNF-03 Hash de contraseñas | `UserCreationForm`/Django auth | Hash gestionado por Django | Implementado |
| RNF-04 Roles y propiedad | Vistas de comercio y filtrado por dueño | Usuario cliente bloqueado; comerciante limitado a su catálogo | Implementado |
| RNF-05 Configuración segura | Variables de entorno y settings | Secretos, hosts, CSRF, cookies seguros en producción | Implementado inicial |
| RNF-06 Contenedores | `Dockerfile`, `docker-compose.yml` | Django y PostgreSQL local | Implementado inicial |

## Casos cubiertos por secuencia

1. Registro: validación, alta con rol, creación condicional del comercio y sesión.
2. Catálogo del comerciante: autorización por rol, validación de propiedad y persistencia de cambios.
