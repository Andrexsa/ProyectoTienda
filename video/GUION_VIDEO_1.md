# Guion Video 1 — MercadoLocal

**Duración estimada:** 5 minutos 40 segundos (máximo permitido: 8 minutos).  
**Participantes:** Andrés Santiago Hincapie Camelo y [agregar integrantes]. Cada integrante debe aparecer en cámara al menos una vez. Ajustar los nombres y turnos antes de grabar.

## 0:00–0:30 — Presentación del equipo

**Andrés:** “Hola, somos el equipo de MercadoLocal. Integran el equipo [nombre], [nombre] y Andrés Santiago Hincapie Camelo. Presentamos la primera entrega: el problema, la solución propuesta y su arquitectura.”

*[Mostrar título del proyecto y nombres. Cada persona saluda o aparece en cámara.]*

## 0:30–1:30 — Problema identificado

**Integrante 2:** “Muchos comercios de barrio publican su oferta en canales distintos o dependen de que el cliente pase por el local. Para quien compra, no siempre es fácil saber qué negocios hay cerca, qué productos tienen disponibles o cómo reservarlos.”

**Andrés:** “Esto reduce la visibilidad digital de pequeños negocios y obliga al cliente a buscar por varios medios. Resolverlo vale la pena porque facilita el descubrimiento de productos locales y centraliza la información básica para comprar y recoger en el comercio.”

*[Mostrar ejemplo sencillo: publicaciones dispersas frente a un catálogo común. No usar datos de negocios reales sin permiso.]*

## 1:30–2:30 — Propuesta de solución

**Integrante 3:** “MercadoLocal será una plataforma web donde los comercios crean un perfil, publican productos y actualizan su disponibilidad. Los clientes pueden buscar por categoría o comercio, recibir recomendaciones personalizadas y enviar un pedido para recogerlo.”

**Andrés:** “La IA es parte central del descubrimiento: analiza preferencias, actividad y atributos del catálogo para ordenar productos disponibles. Cada sugerencia explica su motivo. Para un usuario nuevo, el sistema usa productos populares o recientes como alternativa.”

*[Mostrar prototipo, boceto o flujo: explorar → recomendar → pedir → recoger.]*

## 2:30–4:30 — Arquitectura

**Andrés:** “Django y Django REST Framework forman el backend. Administran usuarios, comercios, productos, permisos y pedidos, y exponen la API que consume la interfaz.”

**Integrante 2:** “La inteligencia artificial se implementará en Python dentro de la aplicación Django para el MVP. El recomendador combina atributos de productos con preferencias e interacciones y descarta elementos no disponibles. PostgreSQL guarda el catálogo, los pedidos y las señales necesarias para personalizar. La recomendación incluirá un motivo que podamos verificar.”

**Integrante 3:** “Node.js con Socket.IO se encarga de avisar en tiempo real cuando cambia el estado de un pedido. Django sigue siendo la fuente oficial del estado: si alguien se desconecta, puede consultarlo de nuevo.”

**Andrés:** “Docker Compose permitirá levantar Django, Node.js y PostgreSQL de forma consistente. En el diagrama de componentes vemos cómo se comunican esos módulos; en el de despliegue, en qué contenedores se ejecuta cada uno.”

*[Compartir el diagrama de componentes y señalar los flujos. Evitar leer cada caja.]*

## 4:30–5:00 — Estado actual

**Integrante 2:** “En esta entrega definimos el SRS, los diagramas UML y el backlog inicial. El repositorio incluye la organización documental y la propuesta técnica; la implementación funcional se desarrollará en las siguientes entregas.”

*[Mostrar el repositorio en GitHub si ya fue publicado. Si aún no, mostrar la estructura local y decir con precisión que está preparado para publicarse.]*

## 5:00–5:30 — Cierre

**Andrés:** “MercadoLocal busca conectar mejor a clientes y comercios de su zona con un catálogo sencillo y recomendaciones útiles. Gracias por ver nuestra presentación.”

*[Todos los integrantes aparecen juntos o en una secuencia final.]*

## Lista rápida de grabación

- [ ] Duración final menor de 8 minutos.
- [ ] Todos los integrantes aparecen al menos una vez.
- [ ] Reemplazar cada marcador de nombre.
- [ ] Mostrar el diagrama de componentes durante la explicación de arquitectura.
- [ ] Mostrar el repositorio solo si está disponible; no afirmar que ya se publicó si aún no se ha creado en GitHub.
- [ ] Verificar audio y legibilidad de los diagramas antes de publicar.
