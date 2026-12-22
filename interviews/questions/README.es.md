# Preguntas de entrevista técnica

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

## Objetivo

Preparar respuestas para 24 preguntas de entrevista técnica con rúbricas

## Cómo practicar

Elige un nivel y responde en voz alta, sin leer la respuesta de ejemplo. Bastan dos o tres minutos por pregunta. Graba tu respuesta o pide a otra persona que escuche. Solo entonces lee la respuesta de abajo, evalúa lo que dijiste y responde la pregunta de seguimiento. La respuesta de ejemplo es una buena respuesta, no un texto para memorizar: usa tus palabras y tus ejemplos.

## Rúbrica

Cada pregunta tiene tres criterios. Da puntos a cada uno:

- **0**: no lo mencionaste, o era incorrecto.
- **1**: lo mencionaste, sin un motivo o un ejemplo.
- **2**: lo explicaste con un motivo o un ejemplo.

El máximo es de 6 puntos por pregunta y 48 por nivel. Con 0 a 2 puntos, estudia la lección otra vez. Con 3 o 4, practica el criterio que faltó. Con 5 o 6, pasa a la pregunta de seguimiento o al siguiente nivel. Los puntos los da una persona: ningún programa y ninguna IA evalúa las respuestas, y el total no predice el resultado de una entrevista real.

## Preguntas

### Junior

1. ¿Qué hace FastAPI, y cuál es el papel de Starlette, Pydantic y Uvicorn?
2. ¿Cómo decide FastAPI si un parámetro viene de la ruta, de la query string o del cuerpo?
3. ¿Cuándo responde una API 404, 409 y 422? Da un ejemplo de cada uno.
4. ¿Por qué usarías modelos diferentes para la entrada y la salida del mismo recurso?
5. ¿Cuál es la diferencia entre PUT y PATCH, y cómo escribes un PATCH con Pydantic?
6. ¿Qué es una dependencia en FastAPI, y por qué no simplemente llamar a la función dentro de la ruta?
7. ¿Qué estado, header y cuerpo enviarías después de crear un producto? ¿Y después de borrarlo?
8. ¿De dónde viene la página /docs, y qué puedes hacer para mejorarla?

### Mid-level

9. ¿Cuándo escribes una ruta con async def, y cuándo con def?
10. ¿Cómo das una sesión de base de datos a cada solicitud, y por qué no compartir una sola?
11. Una lista se vuelve lenta cuando crece el número de elementos. ¿Cómo encuentras y corriges un problema de N+1?
12. Describe el camino de un login con JWT, desde la contraseña hasta una ruta protegida.
13. ¿Cómo pruebas una API que usa una base de datos y autenticación?
14. Los clientes se quejan de que cada error de tu API tiene un formato diferente. ¿Qué haces?
15. Compara la paginación con offset y la paginación con cursor.
16. ¿Cómo guardas contraseñas, y por qué no basta con SHA-256?

### Senior

17. Dos clientes compran la última unidad al mismo tiempo. ¿Cómo garantizas que solo uno lo consiga?
18. Debes dividir la columna name en first_name y last_name sin parar el servicio. ¿Cuál es tu plan?
19. Un campo de una API pública debe cambiar de tipo. ¿Cómo decides si creas una versión 2, y cómo retiras la versión 1?
20. Un endpoint tiene un buen tiempo promedio, pero algunos clientes esperan cinco segundos. ¿Cómo lo investigas?
21. Después de un pedido, el sistema debe enviar una factura. ¿Cuándo basta BackgroundTasks, y cuándo necesitas una cola?
22. El servicio pasa de uno a varios workers y máquinas. ¿Qué puede dejar de funcionar?
23. ¿Cuándo vale la pena separar rutas, servicios y acceso a datos? ¿Cuándo es demasiado?
24. Revisas una API una semana antes de que vaya a producción. ¿Qué compruebas primero?

## Respuestas y rúbricas

### 1. ¿Qué hace FastAPI, y cuál es el papel de Starlette, Pydantic y Uvicorn?

Junior · Dificultad: Fundamental · Lección: [Qué es FastAPI](../../modules/m00/what-is-fastapi/README.es.md)

**Respuesta de ejemplo:** Uvicorn es el servidor: recibe las conexiones y habla ASGI con la aplicación. Starlette le da a FastAPI las rutas, solicitudes, respuestas y middleware. Pydantic valida y convierte los datos. FastAPI une todo: a partir de los tipos de mi función, valida la solicitud, resuelve las dependencias y escribe el documento OpenAPI.

**Criterios:**

- Separa el servidor de la aplicación y menciona ASGI entre ellos
- Dice que Pydantic valida datos y Starlette se ocupa de HTTP
- Explica que los tipos de la función crean la validación y la documentación

**Seguimiento:** ¿Qué ocurre si inicias la aplicación sin un servidor como Uvicorn?

### 2. ¿Cómo decide FastAPI si un parámetro viene de la ruta, de la query string o del cuerpo?

Junior · Dificultad: Fundamental · Lección: [Recibir un cuerpo de solicitud](../../modules/m01/request-body-basics/README.es.md)

**Respuesta de ejemplo:** Si el nombre está en la ruta, es un path parameter. Si el tipo es simple, como int o str, viene de la query string. Si el tipo es un modelo de Pydantic, viene del cuerpo JSON. Cuando necesito otra cosa, lo digo con Annotated y Query, Header, Cookie, Form o Body.

**Criterios:**

- Da la regla del nombre en la ruta
- Distingue tipos simples de modelos de Pydantic
- Muestra cómo cambiar el origen con Annotated

**Seguimiento:** ¿Cómo haces obligatorio un query parameter?

### 3. ¿Cuándo responde una API 404, 409 y 422? Da un ejemplo de cada uno.

Junior · Dificultad: Intermedia · Lección: [Leer errores de validación (422)](../../modules/m02/validation-errors/README.es.md)

**Respuesta de ejemplo:** 404: la dirección o el producto no existe. 409: la solicitud es válida, pero entra en conflicto con el estado actual, como crear un SKU que ya existe. 422: los datos no siguen las reglas, como una cantidad negativa. FastAPI envía el 422 antes de que se ejecute mi función; yo lanzo 404 y 409 con HTTPException.

**Criterios:**

- Da un ejemplo correcto de cada estado
- Sabe que la validación se ejecuta antes de la función
- Dice que estos son errores que el cliente puede corregir, a diferencia de 500

**Seguimiento:** ¿Por qué es mala idea un 200 con un mensaje de error en el cuerpo?

### 4. ¿Por qué usarías modelos diferentes para la entrada y la salida del mismo recurso?

Junior · Dificultad: Intermedia · Lección: [Modelos separados de entrada y salida](../../modules/m02/input-output-models/README.es.md)

**Respuesta de ejemplo:** El cliente no debe elegir campos como el ID, ni recibir campos como el costo o el hash de una contraseña. Con un modelo para la creación y otro para la respuesta, cada uno dice exactamente lo que se permite. Si la base de datos cambia, el contrato público no cambia por accidente.

**Criterios:**

- Protege campos que el cliente no debe escribir
- Protege campos que el cliente no debe ver
- Relaciona el modelo de salida con response_model o el tipo de retorno

**Seguimiento:** ¿Qué ocurre con un campo extra que devuelve tu función?

### 5. ¿Cuál es la diferencia entre PUT y PATCH, y cómo escribes un PATCH con Pydantic?

Junior · Dificultad: Fundamental · Lección: [Actualizaciones parciales con PATCH](../../modules/m02/partial-updates/README.es.md)

**Respuesta de ejemplo:** PUT reemplaza todo el recurso, así que el cliente envía todos los campos. PATCH cambia solo lo que se envió. En el modelo de PATCH los campos son opcionales, y uso model_dump con exclude_unset=True para separar un campo que no se envió de uno enviado con un valor.

**Criterios:**

- Explica reemplazo y cambio parcial
- Usa exclude_unset o una idea equivalente
- Nota la diferencia entre un campo ausente y null

**Seguimiento:** ¿Es PUT idempotente? ¿Y PATCH?

### 6. ¿Qué es una dependencia en FastAPI, y por qué no simplemente llamar a la función dentro de la ruta?

Junior · Dificultad: Intermedia · Lección: [Inyección de dependencias con Depends](../../modules/m03/dependency-injection/README.es.md)

**Respuesta de ejemplo:** Es una función que FastAPI llama antes de la ruta, con parámetros leídos de la solicitud. La ruta solo declara lo que necesita. La regla se escribe una vez, sus parámetros aparecen en la documentación, un recurso se puede cerrar con yield, y las pruebas pueden sustituirla con dependency_overrides.

**Criterios:**

- Dice que FastAPI llama a la función y lee sus parámetros
- Da un uso real, como una sesión o el usuario actual
- Menciona una ventaja sobre la llamada directa

**Seguimiento:** ¿Qué ocurre cuando dos dependencias de la misma solicitud necesitan la misma tercera?

### 7. ¿Qué estado, header y cuerpo enviarías después de crear un producto? ¿Y después de borrarlo?

Junior · Dificultad: Fundamental · Lección: [Elegir códigos de estado](../../modules/m01/status-codes/README.es.md)

**Respuesta de ejemplo:** Después de la creación: 201, el header Location con la dirección del producto nuevo, y el producto en el cuerpo, con los campos creados por el servidor. Después de borrar: 204 sin cuerpo. Si el producto no existe, 404.

**Criterios:**

- Usa 201 y 204 en los lugares correctos
- Menciona Location para la creación
- Sabe que 204 no tiene cuerpo y que FastAPI usa 200 de forma predeterminada

**Seguimiento:** ¿Qué debería ocurrir cuando el cliente borra el mismo producto dos veces?

### 8. ¿De dónde viene la página /docs, y qué puedes hacer para mejorarla?

Junior · Dificultad: Fundamental · Lección: [Documentación interactiva: Swagger UI y ReDoc](../../modules/m00/interactive-docs/README.es.md)

**Respuesta de ejemplo:** FastAPI crea un documento OpenAPI a partir de las rutas, los tipos y los modelos, y lo sirve en /openapi.json. Swagger UI solo muestra ese documento. Lo mejoro con buenos nombres, un resumen y una descripción, ejemplos en los campos, tags y los errores que puede enviar cada operación.

**Criterios:**

- Separa el documento OpenAPI de la página que lo muestra
- Dice que el documento viene del código
- Da al menos dos mejoras concretas

**Seguimiento:** ¿Ocultar /docs en producción protege la API?

### 9. ¿Cuándo escribes una ruta con async def, y cuándo con def?

Mid-level · Dificultad: Intermedia · Lección: [Path operations síncronas o asíncronas](../../modules/m08/sync-vs-async/README.es.md)

**Respuesta de ejemplo:** Con async def, la ruta se ejecuta en el event loop, así que todo lo lento dentro de ella debe usar await con una biblioteca async. Con def, FastAPI la ejecuta en un pool de hilos, así que una llamada bloqueante, como una sesión normal de base de datos, no detiene las otras solicitudes. El peor caso es una llamada bloqueante dentro de async def. Para cálculo pesado, ninguno ayuda: usa otro proceso.

**Criterios:**

- Dice dónde se ejecuta cada tipo de ruta
- Identifica la llamada bloqueante dentro de async def como el error principal
- Conoce el límite de los hilos o el caso del cálculo pesado

**Seguimiento:** ¿Cómo descubrirías que una ruta está bloqueando el event loop?

### 10. ¿Cómo das una sesión de base de datos a cada solicitud, y por qué no compartir una sola?

Mid-level · Dificultad: Intermedia · Lección: [Una sesión por solicitud](../../modules/m05/session-per-request/README.es.md)

**Respuesta de ejemplo:** Un engine vive durante toda la aplicación y tiene el pool de conexiones. Una dependencia con yield abre una Session para cada solicitud y la cierra al final. Una sesión guarda los objetos y la transacción de una unidad de trabajo y no es segura para varios hilos: si se comparte, una solicitud ve o deshace los cambios de otra.

**Criterios:**

- Separa el engine de la sesión
- Usa una dependencia que cierra la sesión también después de un error
- Explica el riesgo de compartir la transacción o los objetos

**Seguimiento:** ¿Dónde llamas a commit: en la ruta, en el servicio o en la dependencia?

### 11. Una lista se vuelve lenta cuando crece el número de elementos. ¿Cómo encuentras y corriges un problema de N+1?

Mid-level · Dificultad: Intermedia · Lección: [Relaciones y estrategias de carga](../../modules/m05/relationships/README.es.md)

**Respuesta de ejemplo:** Cuento las consultas de una solicitud, con el log del engine o un evento. Si hay una consulta para la lista y otra para cada elemento, una relación se está cargando dentro del bucle. La cargo junto con selectinload, o joinedload cuando es un solo objeto, y solo las columnas que usa la respuesta. Después escribo una prueba que limita el número de consultas.

**Criterios:**

- Mide el número de consultas antes de cambiar el código
- Explica de dónde vienen las consultas adicionales
- Lo corrige con carga anticipada y evita que vuelva

**Seguimiento:** ¿Cuándo puede ser peor cargar todo junto?

### 12. Describe el camino de un login con JWT, desde la contraseña hasta una ruta protegida.

Mid-level · Dificultad: Intermedia · Lección: [Emitir y validar tokens](../../modules/m06/tokens/README.es.md)

**Respuesta de ejemplo:** El cliente envía el usuario y la contraseña en un formulario, con HTTPS. El servidor compara la contraseña con el hash guardado y firma un token con el usuario y una expiración corta. El cliente lo envía en Authorization: Bearer. Una dependencia verifica la firma, el algoritmo y la expiración, carga el usuario y responde 401 si algo está mal. Otra comprueba el permiso y responde 403.

**Criterios:**

- Describe los pasos en el orden correcto
- Verifica firma, algoritmo y expiración
- Separa autenticación, 401, de autorización, 403

**Seguimiento:** ¿Cómo terminas el acceso de un usuario antes de que expire el token?

### 13. ¿Cómo pruebas una API que usa una base de datos y autenticación?

Mid-level · Dificultad: Intermedia · Lección: [Una estrategia de pruebas para APIs](../../modules/m07/testing-strategy/README.es.md)

**Respuesta de ejemplo:** Uso TestClient y miro el estado y el cuerpo, como lo haría un cliente. Cada prueba recibe su propia base de datos, con dependency_overrides en la sesión. En la mayoría de las pruebas, sustituyo al usuario actual; algunas usan el login real, un token incorrecto y un usuario sin permiso. Las reglas de negocio tienen pruebas directas, sin HTTP. También pruebo los errores, no solo el éxito.

**Criterios:**

- Aísla los datos de cada prueba
- Usa overrides, pero mantiene algunas pruebas con la autenticación real
- Prueba errores y permisos, no solo el éxito

**Seguimiento:** ¿Qué puede ocultar una prueba con SQLite cuando producción usa PostgreSQL?

### 14. Los clientes se quejan de que cada error de tu API tiene un formato diferente. ¿Qué haces?

Mid-level · Dificultad: Intermedia · Lección: [Un contrato de error consistente](../../modules/m04/error-contract/README.es.md)

**Respuesta de ejemplo:** Elijo un formato, como application/problem+json de la RFC 9457, con un código estable para programas y un texto para personas. Después registro manejadores para las excepciones de mi código, para la HTTPException de Starlette, para la validación y para las inesperadas. El último no muestra detalles internos. Documento los errores y pruebo cada uno. Si el formato cambia para clientes existentes, hace falta una versión nueva o una transición.

**Criterios:**

- Define un formato con un campo estable para programas
- Cubre errores de validación, del framework e inesperados
- Protege detalles internos y clientes existentes

**Seguimiento:** ¿Qué registras en el log que no envías al cliente?

### 15. Compara la paginación con offset y la paginación con cursor.

Mid-level · Dificultad: Avanzada · Lección: [Paginación, filtros y ordenación](../../modules/m04/pagination/README.es.md)

**Respuesta de ejemplo:** Offset es simple y permite ir a cualquier página, pero la base de datos lee y descarta todas las filas anteriores, y una inserción entre dos solicitudes repite u oculta elementos. Un cursor guarda la posición del último elemento, como la fecha y el ID, así que cada página cuesta lo mismo y no se desplaza. A cambio, no se puede saltar a la página 50. Los dos necesitan un orden único y un límite máximo.

**Criterios:**

- Da una ventaja y un problema de cada uno
- Exige un orden único
- Exige un tamaño máximo para la página

**Seguimiento:** ¿Devolverías siempre el número total de elementos?

### 16. ¿Cómo guardas contraseñas, y por qué no basta con SHA-256?

Mid-level · Dificultad: Intermedia · Lección: [Hash de contraseñas](../../modules/m06/password-hashing/README.es.md)

**Respuesta de ejemplo:** Guardo solo un hash hecho para contraseñas, como Argon2id, con un salt aleatorio para cada una, mediante una biblioteca conocida. SHA-256 es rápido, así que quien tenga la tabla filtrada puede probar miles de millones de contraseñas. Argon2 es lento y usa memoria a propósito. Los parámetros se guardan con el hash, así que puedo reforzarlos después, en el siguiente login.

**Criterios:**

- Usa un hash lento hecho para contraseñas, con salt
- Explica el ataque después de una filtración
- Usa una biblioteca y nunca escribe la contraseña en un log

**Seguimiento:** ¿Para qué sirve el salt, si se guarda junto al hash?

### 17. Dos clientes compran la última unidad al mismo tiempo. ¿Cómo garantizas que solo uno lo consiga?

Senior · Dificultad: Avanzada · Lección: [Transacciones, restricciones y errores de integridad](../../modules/m05/transactions-and-integrity/README.es.md)

**Respuesta de ejemplo:** Leer la cantidad y guardar el resultado después pierde una actualización. Pongo la condición en el propio cambio: UPDATE con quantity >= n en el WHERE, y compruebo el número de filas. Si es cero, respondo 409. El pedido y el stock van en la misma transacción, y una restricción CHECK impide un valor negativo. Cuando la regla involucra más filas, uso un lock o una columna de versión. Para solicitudes repetidas, añado una clave de idempotencia.

**Criterios:**

- Muestra cómo se pierde la actualización
- Deja que la base de datos decida, en un solo paso o con un lock
- Mantiene el pedido y el stock en una transacción

**Seguimiento:** ¿Por qué un lock en Python no lo resuelve con cuatro workers?

### 18. Debes dividir la columna name en first_name y last_name sin parar el servicio. ¿Cuál es tu plan?

Senior · Dificultad: Avanzada · Lección: [Evolucionar datos con seguridad](../../modules/m05/data-evolution/README.es.md)

**Respuesta de ejemplo:** Primero añado las dos columnas, aceptando NULL. Después publico un código que escribe en la antigua y en las nuevas, y copio las filas antiguas en lotes pequeños. Después de comprobar los datos, publico un código que lee las nuevas. Solo cuando ninguna versión usa la columna antigua la elimino. Cada paso funciona con la versión anterior, así que puedo volver atrás. También decido quién corrige los nombres que no se pueden dividir automáticamente.

**Criterios:**

- Separa el plan en pasos compatibles con dos versiones
- Copia y comprueba los datos antiguos
- Dice cómo volver atrás y cuándo se puede quitar la columna antigua

**Seguimiento:** ¿Cuál es el riesgo de un downgrade que elimina las columnas nuevas?

### 19. Un campo de una API pública debe cambiar de tipo. ¿Cómo decides si creas una versión 2, y cómo retiras la versión 1?

Senior · Dificultad: Avanzada · Lección: [Estrategias de versionado de API](../../modules/m09/versioning-strategies/README.es.md)

**Respuesta de ejemplo:** Cambiar un tipo rompe a los clientes. Primero intento un cambio compatible: un campo nuevo junto al antiguo. Si cambian muchas cosas, creo la versión 2, con las mismas reglas de negocio y solo otra capa de modelos. En la versión 1, la marco como obsoleta, envío Deprecation, Sunset y Link, aviso a los clientes y mido quién la usa todavía. La apago después de la fecha anunciada, cuando el uso es conocido.

**Criterios:**

- Reconoce el cambio que rompe e intenta uno compatible
- No duplica las reglas de negocio entre versiones
- Anuncia una fecha y mide el uso antes de apagarla

**Seguimiento:** ¿Cómo te avisa una prueba de que un cambio rompe el contrato?

### 20. Un endpoint tiene un buen tiempo promedio, pero algunos clientes esperan cinco segundos. ¿Cómo lo investigas?

Senior · Dificultad: Avanzada · Lección: [Medir el rendimiento](../../modules/m08/measuring-performance/README.es.md)

**Respuesta de ejemplo:** El promedio oculta los casos lentos, así que miro percentiles, como p95 y p99, y lo que tienen en común las solicitudes lentas: cliente, tamaño, hora. Después divido el tiempo de una solicitud: espera de conexión, consultas, llamadas externas, serialización. Compruebo llamadas bloqueantes en async def y un pool lleno. Cambio una cosa, mido otra vez con datos parecidos y defino un límite y una alerta.

**Criterios:**

- Usa percentiles y grupos en lugar del promedio
- Divide el tiempo antes de proponer una corrección
- Mide otra vez después de un cambio

**Seguimiento:** ¿Cuándo añadirías una caché, y qué problema nuevo trae?

### 21. Después de un pedido, el sistema debe enviar una factura. ¿Cuándo basta BackgroundTasks, y cuándo necesitas una cola?

Senior · Dificultad: Avanzada · Lección: [Tareas en segundo plano](../../modules/m08/background-tasks/README.es.md)

**Respuesta de ejemplo:** BackgroundTasks se ejecuta en el mismo proceso, después de la respuesta. Basta para un trabajo corto que se puede perder, como una métrica. Una factura no se puede perder, así que guardo el pendiente en la misma transacción del pedido, y otro proceso lo lee, reintenta después de un error y registra el resultado. Como un intento se puede repetir, el envío debe ser idempotente. También vigilo el pendiente más antiguo.

**Criterios:**

- Explica lo que se pierde cuando el proceso se detiene
- Guarda el trabajo pendiente junto con el pedido
- Planea reintentos y entregas repetidas

**Seguimiento:** ¿Qué haces con una factura que falla en todos los intentos?

### 22. El servicio pasa de uno a varios workers y máquinas. ¿Qué puede dejar de funcionar?

Senior · Dificultad: Avanzada · Lección: [Workers, concurrencia y límites](../../modules/m08/workers-and-concurrency/README.es.md)

**Respuesta de ejemplo:** Todo lo que está en la memoria del proceso: cachés, contadores, límites de tasa, locks y sesiones de usuarios pasan a tener una copia en cada uno, así que van a una base de datos o un servicio compartido. Las tareas en el lifespan se ejecutan una vez por proceso, y las migraciones deben ejecutarse una vez, antes. Los archivos locales no se comparten. Las conexiones se multiplican: workers por el tamaño del pool debe caber en la base de datos. La comprobación de salud y el cierre también deben funcionar en cada proceso.

**Criterios:**

- Encuentra el estado en memoria y lo mueve
- Calcula el total de conexiones con la base de datos
- Separa lo que se ejecuta una vez de lo que se ejecuta en cada proceso

**Seguimiento:** ¿Cómo cambias la versión sin perder solicitudes?

### 23. ¿Cuándo vale la pena separar rutas, servicios y acceso a datos? ¿Cuándo es demasiado?

Senior · Dificultad: Intermedia · Lección: [Separar rutas, servicios y repositorios](../../modules/m03/service-layer/README.es.md)

**Respuesta de ejemplo:** Las separo cuando hay reglas de negocio usadas en más de un lugar, como una API y una tarea programada, o cuando quiero probarlas sin HTTP. La ruta traduce HTTP, el servicio decide y lanza sus propias excepciones. En un CRUD pequeño sin reglas, una capa que solo pasa la llamada añade archivos y ningún valor. Empiezo simple y muevo la regla cuando aparece.

**Criterios:**

- Da un motivo concreto para separar
- Mantiene HTTP fuera de las reglas de negocio
- Reconoce el costo de una capa sin regla

**Seguimiento:** ¿Cómo introduces esta separación en un proyecto grande que ya existe?

### 24. Revisas una API una semana antes de que vaya a producción. ¿Qué compruebas primero?

Senior · Dificultad: Avanzada · Lección: [Secretos, límites de tasa y hardening](../../modules/m06/secrets-and-hardening/README.es.md)

**Respuesta de ejemplo:** Empiezo por lo que no se puede deshacer. Datos: ¿existe un backup probado, y las migraciones se probaron con una copia? Acceso: ¿qué rutas funcionan sin autenticación, y puede un usuario leer los datos de otro? Secretos: ¿están fuera del repositorio y son diferentes en cada entorno? Después, límites de tamaño y de tasa, timeouts, errores sin detalles internos, logs sin datos personales, salud, alertas y cómo volver atrás. Cada hallazgo recibe una prioridad y un responsable.

**Criterios:**

- Ordena las comprobaciones por riesgo, en lugar de una lista sin prioridad
- Comprueba si un usuario puede alcanzar los datos de otro
- Incluye la recuperación: backup, alerta y vuelta a la versión anterior

**Seguimiento:** ¿Qué hallazgo te haría retrasar el lanzamiento?

## Navegación

[Guía](../../docs/localized/README.es.md) · [Anterior: Desafíos](../../challenges/README.es.md) · [Siguiente: Simulacro de entrevista Junior](../mocks/junior/README.es.md)
