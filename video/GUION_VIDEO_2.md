# Guion del Video 2 — MercadoLocal

**Duración objetivo: 6 minutos.** Máximo permitido: 8 minutos. Grabar la aplicación en ejecución y reemplazar los marcadores del equipo.

## 0:00–0:30 | Presentación

**Andrés:** “Somos el equipo de MercadoLocal. En esta segunda entrega implementamos el primer núcleo funcional para acercar a clientes y comercios del barrio.”

## 0:30–3:30 | Demostración

- **Registro, 45 s:** crear cuenta de cliente y cuenta de comerciante con nombre del comercio y barrio.
- **Login y roles, 30 s:** cerrar sesión, ingresar como comerciante y mostrar su panel. Aclarar que el cliente no tiene permisos del catálogo comercial.
- **CRUD, 1 min 15 s:** crear un producto, modificar precio o disponibilidad y eliminar el producto de prueba. Mostrar el catálogo público y la búsqueda.
- **Django Admin, 30 s:** ingresar a `/admin/` con superusuario y mostrar usuarios, comercios y productos.
- **Recomendador IA, 30 s:** mostrar categorías de interés y sugerencias explicables. Explicar que la primera versión puntúa coincidencias de categoría/texto, filtra productos no disponibles y usa recencia como fallback.

## 3:30–5:30 | Explicación técnica

- **Modelos y base de datos, 50 s:** mostrar `core/models.py`: usuario con rol, comercio y producto. Django usa SQLite al ejecutarse localmente y PostgreSQL con Compose.
- **Autenticación y permisos, 35 s:** mencionar hash de contraseñas de Django, token CSRF y restricción de cada operación al comercio propietario.
- **Docker, 35 s:** mostrar `Dockerfile`, `docker-compose.yml` y `.env.example`. Compose levanta Django y PostgreSQL.

## 5:30–6:00 | Cierre

**Andrés:** “El diagrama de secuencia resume cómo validamos registros y cambios del catálogo. Esta versión cubre autenticación, roles y CRUD. Los pedidos y notificaciones quedan identificados para la siguiente iteración.”

**Grabación:** todos los integrantes deben aparecer. No mostrar contraseñas ni datos personales reales. Publicar el video y la aplicación solo cuando sus enlaces estén activos.
