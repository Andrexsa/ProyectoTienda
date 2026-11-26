# Backlog inicial de MercadoLocal

Estimación relativa: puntos Fibonacci (1, 2, 3, 5, 8). Prioridad: Must / Should. Las historias se plantean para un MVP académico; las dependencias se resuelven primero.

| ID | Prioridad | Historia de usuario | Criterios de aceptación resumidos | Puntos |
|---|---|---|---|---:|
| HU-01 | Must | Como usuario, quiero registrarme con un rol de cliente o comerciante para usar las funciones correspondientes. | Valida correo único; contraseña segura; confirma creación; asigna rol permitido. | 3 |
| HU-02 | Must | Como usuario registrado, quiero iniciar y cerrar sesión para proteger mi cuenta. | Credenciales válidas crean sesión/token; inválidas muestran error claro; cierre invalida acceso. | 3 |
| HU-03 | Must | Como comerciante, quiero crear el perfil de mi negocio para que los clientes lo encuentren. | Guarda nombre, descripción, zona, horario y estado; solo propietario puede editar. | 3 |
| HU-04 | Must | Como comerciante, quiero publicar y editar productos para mostrar mi oferta. | Producto tiene nombre, categoría, precio y descripción; cambios quedan guardados. | 5 |
| HU-05 | Must | Como comerciante, quiero marcar un producto disponible o pausado para mantener el catálogo actualizado. | Estado visible al cliente; pausado no se puede pedir ni recomendar. | 2 |
| HU-06 | Must | Como cliente, quiero buscar y filtrar productos por categoría, comercio y disponibilidad. | Resultados cumplen filtros; vacío presenta mensaje; se puede abrir detalle. | 5 |
| HU-07 | Must | Como cliente, quiero recibir recomendaciones personalizadas para descubrir productos pertinentes. | Ranking usa preferencias/actividad y atributos del producto; excluye no disponibles; muestra motivo verificable. | 8 |
| HU-08 | Must | Como cliente nuevo, quiero recomendaciones útiles aunque no tenga historial. | Fallback por popularidad o recencia; solo incluye productos disponibles; se explica como tendencia/novedad. | 3 |
| HU-09 | Should | Como cliente, quiero guardar preferencias de categorías para personalizar mis recomendaciones. | Puede seleccionar y cambiar preferencias; nuevo ranking refleja los cambios. | 3 |
| HU-10 | Must | Como cliente, quiero agregar productos al carrito y crear un pedido para recogerlo. | Un pedido pertenece a un comercio; valida stock/estado y precio vigente al confirmar; genera número y estado recibido. | 8 |
| HU-11 | Must | Como comerciante, quiero aceptar o rechazar pedidos para gestionar solicitudes recibidas. | Solo modifica pedidos propios y en estado permitido; registra fecha y nuevo estado. | 5 |
| HU-12 | Must | Como comerciante, quiero marcar un pedido listo y completado para cerrar la recogida. | Transiciones válidas; cliente ve el estado actualizado. | 3 |
| HU-13 | Should | Como cliente, quiero recibir avisos cuando cambie el estado de mi pedido. | Evento Socket.IO solo llega al usuario autorizado; estado sigue consultable desde API. | 5 |
| HU-14 | Should | Como administrador, quiero activar o suspender comercios para moderar el piloto. | Solo rol administrador puede cambiar estado; comercio suspendido no publica catálogo. | 3 |
| HU-15 | Should | Como responsable del proyecto, quiero registrar interacciones de recomendación para evaluar el ranking. | Registra impresión/selección con fecha e IDs internos; no guarda datos innecesarios; se puede consultar métricas básicas. | 3 |
| HU-16 | Must | Como equipo de desarrollo, queremos ejecutar los servicios con Docker Compose para reproducir el entorno. | Configuración documentada; servicios levantan y se conectan; secretos no quedan en el repositorio. | 5 |

## Orden sugerido

1. HU-16 (base reproducible), HU-01 y HU-02 (identidad).
2. HU-03, HU-04 y HU-05 (comercios y catálogo).
3. HU-06, HU-07, HU-08 y HU-09 (descubrimiento e IA).
4. HU-10, HU-11, HU-12 y HU-13 (pedidos y avisos).
5. HU-14 y HU-15 (administración y evaluación).

## Definición de terminado

Una historia está terminada cuando cumple sus criterios de aceptación, está integrada a la rama principal, tiene validación documentada, no expone secretos y su uso se explica en el README. La implementación y las pruebas se planifican en las siguientes entregas.
