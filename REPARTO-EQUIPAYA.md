# Evaluación EquipaYa — Cómo nos repartimos el trabajo

Equipo: **Angel, Dan y Leo**
Negocio: alquiler de equipos audiovisuales (clientes, equipos, alquileres)
Tecnología: consola en Java + MySQL (XAMPP, usuario `root`, sin contraseña)
Fecha de entrega: ______

> Regla del curso: el código lo escribimos nosotros, cada uno entendiendo lo que hace. Este documento solo dice **qué** hay que hacer, **quién** y **con qué pistas**. No trae el código ni las respuestas redactadas.

---

## 1. ¿Qué nos pide la evaluación?

| Parte | Qué hay que entregar | Puntos |
|---|---|---|
| a) | Script SQL de las 3 tablas, justificando claves, restricciones y cómo se guarda el tipo de equipo (para reconstruir el objeto correcto desde Java) | 4 |
| b) | Modelo de clases: qué es clase abstracta, qué es interfaz, y por qué no se eligió la otra opción en cada caso | 4 |
| c) | Aplicación en capas que cumpla los **6 requerimientos del dueño**, dejando claro cómo se resuelve cada uno y justificando la organización | 12 |

Cada requerimiento se evalúa **por separado** (12 ÷ 6 = probablemente 2 puntos cada uno; el enunciado no lo dice). Por eso cada requerimiento necesita su propio párrafo de "cómo lo resolvimos" y su propia prueba.

### Los 6 requerimientos del dueño (resumidos)

1. Nunca más: el sistema dice "alquilado" y el equipo sigue libre, ni al revés.
2. Un equipo que ya está fuera no se puede volver a alquilar.
3. Buscar clientes escribiendo solo una parte del nombre, sin que un texto raro devuelva a todos.
4. Fin de mes: lo facturado por cada tipo de equipo (siempre en el mismo orden) y los alquileres pendientes de devolución con **nombre del cliente y descripción del equipo**, no códigos.
5. Consultar al mismo cliente por su documento muchas veces al día sin que el sistema se ponga lento.
6. Poder pasar a PostgreSQL y agregar drones el próximo año sin rehacer el sistema.

### Reglas de cobro (para el cálculo del monto)

- **Cámaras:** tarifa × días, más seguro obligatorio del 15 %.
- **Iluminación:** tarifa × días, con 10 % de descuento si el alquiler **pasa** de 5 días.
- **Audio:** tarifa × días, cobrando siempre como mínimo 2 días.

---

## 2. Lo que se puede usar y lo que NO (semanas 1 a 11)

- **Sí:** clases abstractas e interfaces (sem. 9), JDBC, `Statement` y `PreparedStatement` (sem. 10 y 11), MVC con `ArrayList` (sem. 11), `HashMap` (sem. 8), `Scanner`.
- **NO:** patrón DAO, interfaces DAO / `DAOImpl` / `GenericDAO`, ni transacciones (`setAutoCommit`, `commit`, `rollback`). Todo eso es de la **semana 12** y el profesor dijo que no se use.
- El requerimiento 1 "pide" una transacción, pero no la podemos usar. La pregunta guía es: **¿qué orden de operaciones hace que un corte de luz a la mitad no deje a un equipo libre que ya está alquilado?**
- No usar construcciones que no vimos (en el Lab 10 el profesor marcó `isBeforeFirst()` y `useLocale(...)`).

---

## 3. Estructura del proyecto (MVC de la semana 11)

```
src/
├── models/        una ficha por tabla + la jerarquía de equipos
├── controllers/   reglas del negocio y coordinan entre la vista y el conector
├── services/      DatabaseConnector (UNA sola clase; es la única que ejecuta SQL)
├── views/         menús de consola (el Scanner vive aquí)
└── Main.java      solo crea la vista principal y la arranca
```

Reglas que usamos los tres (para que todo encaje):

1. **Una sola** clase `DatabaseConnector`. Nadie crea su propio conector. Los controladores reciben la conexión por constructor.
2. Los controladores **no** usan `Scanner` ni imprimen menús. La vista lee, arma los datos y se los pasa al controlador.
3. Todo valor del usuario va con `?` y `PreparedStatement`, nunca pegado al SQL. Los `?` se numeran desde 1 y los `set` van en el mismo orden.
4. Montos como `double` en Java y `DECIMAL(10,2)` en SQL (no `float`).
5. Nombres de columnas iguales en el script SQL y en los `get("...")` del `ResultSet`.
6. Cerrar `ResultSet` antes que el `PreparedStatement`, y este antes que la `Connection`.
7. `@Override` en toda sobrescritura.
8. `Scanner`: validar con `hasNextInt()` / `hasNextDouble()` y cerrarlo al terminar.

---

## 4. Reparto por persona

> Propuesta siguiendo lo del Lab 11 (Angel: conector y la parte más delicada; Dan: personas/clientes; Leo: el resto + la vista). Si prefieren cambiarlo, edítenlo aquí y avisen a los otros dos.

### Angel — Base de datos + alquileres (requerimientos 1 y 2)

Archivos: `equipaya.sql`, `services/DatabaseConnector.java`, `models/Alquiler.java`, `controllers/AlquilerController.java`

- [ ] **Parte a)** Script SQL completo: `CREATE DATABASE` y `USE`, las 3 tablas, claves foráneas, datos de prueba en **todas** las tablas.
- [ ] Publicar el script **primero** (los otros dos dependen de los nombres de tablas y columnas).
- [ ] `DatabaseConnector`: url, usuario y contraseña, abre la conexión una vez, la entrega con un método y la cierra al salir.
- [ ] `Alquiler` (ficha) y `AlquilerController`: registrar alquiler, registrar devolución, listar.
- [ ] **Req. 1 y 2:** que alquilar y devolver mantengan alquiler y equipo coherentes, y que un equipo fuera no se pueda alquilar.
- [ ] Redactar el párrafo de justificación del script (a) y de los requerimientos 1 y 2.

Pistas (pregúntate):
- ¿Qué tipo de dato conviene para el documento (DNI o RUC)? ¿Puede empezar con cero?
- ¿Qué clave en `cliente` te da un índice para buscar por documento sin trabajo extra?
- Para el tipo de equipo: ¿una columna de texto o una tabla `tipo_equipo`? Cuando llegue el dron, ¿cuál necesita `ALTER TABLE` y cuál solo un `INSERT`?
- ¿Qué pasa si el `INSERT` del alquiler falla **después** de marcar el equipo como ocupado? ¿Y si se corta la luz entre las dos operaciones?
- Un `UPDATE` con condición (`WHERE disponible = TRUE`) devuelve filas afectadas: ¿qué te dice cuando devuelve 0?
- Al arrancar el programa, ¿cómo detectarías un equipo marcado como ocupado sin alquiler abierto, o al revés?
- Checklist de scripts (Lab 10): `DEFAULT (CURRENT_DATE)` con paréntesis, tipos iguales en las claves foráneas, datos de prueba con códigos que **sí existen**.

### Leo — Equipos y modelo de clases (parte b y requerimientos 4a y 6) + la vista principal

Archivos: `models/Equipo.java` y sus hijas, la interfaz, `controllers/EquipoController.java`, `views/MainView.java`, `Main.java`

- [ ] **Parte b)** Modelo de clases: la clase abstracta, las clases hijas (una por tipo) y la interfaz. Diagrama UML simple que coincida con el código.
- [ ] Cálculo del monto de cada tipo según las reglas de cobro (cada tipo con su propia lógica).
- [ ] `EquipoController`: registrar, listar, buscar, actualizar y eliminar equipos; **un solo lugar** donde se decide qué clase concreta crear a partir del tipo guardado en la base de datos.
- [ ] **Req. 4a:** facturación por tipo de equipo, siempre en el mismo orden (aparecen los tres tipos aunque alguno tenga 0).
- [ ] **Req. 6:** que agregar drones o cambiar a PostgreSQL no obligue a rehacer.
- [ ] `MainView` (menú principal) y `Main`: **solo después** de que existan los controladores. Cada quien aporta su submenú y Leo los une.
- [ ] Redactar la justificación de la parte b) y de los requerimientos 4a y 6.

Pistas (pregúntate):
- ¿Qué comportamiento es obligatorio en **todos** los equipos? Eso va a la clase abstracta.
- ¿Qué regla existe solo en **algunos** tipos (y podría existir o no en un dron)? Eso es una capacidad, y va a una interfaz. ¿Por qué una clase abstracta no sirve para eso?
- Ejemplo de otro negocio (no es la solución): una biblioteca con `Material` abstracta, `Libro`, `Revista`, `DVD`, y una interfaz `Renovable` que solo algunos implementan.
- Si un método abstracto existe para distinguir comportamientos, **úsalo** al recorrer la colección. Un método abstracto que nadie llama bajó nota en el Lab 9.
- No instanciar la clase abstracta ni la interfaz, y `super(...)` debe ser la primera línea de cada constructor hijo.
- Trampas del cobro: "pasa de 5 días" es `> 5`; audio cobra `max(días, 2)`; define sobre qué se calcula el 15 % y redondea a 2 decimales.
- ¿Cuál es el **único** lugar del programa que conoce los nombres de las clases concretas?
- Lo que cambia de MySQL a PostgreSQL es la URL, el driver y el autoincremental. Mantén el resto del SQL estándar.

### Dan — Clientes y consultas (requerimientos 3, 4b y 5)

Archivos: `models/Cliente.java`, `controllers/ClienteController.java`, y la consulta de pendientes

- [ ] `Cliente` (ficha) y `ClienteController`: registrar, listar, buscar por documento, actualizar y eliminar.
- [ ] **Req. 3:** buscador por parte del nombre.
- [ ] **Req. 4b:** lista de alquileres pendientes de devolución mostrando nombre del cliente y descripción del equipo (no códigos).
- [ ] **Req. 5:** consulta rápida de un cliente por documento.
- [ ] Antes de eliminar un cliente con alquileres pendientes, avisar (error del Lab 9: referencias huérfanas).
- [ ] Redactar la justificación de los requerimientos 3, 4b y 5.

Pistas (pregúntate):
- En `LIKE`, los caracteres `%` y `_` son **comodines**. ¿Qué pasa si el usuario escribe solo `%`? ¿Y si deja el texto vacío?
- `PreparedStatement` te protege de inyección SQL, pero no de los comodines. Sin usar nada que no se vio en clase: ¿se puede revisar el texto en Java (String) y rechazarlo antes de armar el parámetro?
- Pendientes de devolución: ¿qué columna marca que aún no volvió? ¿Qué `JOIN` hace falta para traer el nombre y la descripción?
- Rendimiento: el índice (clave o `UNIQUE` en `documento`) hace el trabajo en la base; además, ¿qué pasa si el programa abre una conexión nueva por cada consulta?
- Para el mes de facturación (si se filtra): comparar fechas con rango (`>=` y `<`) es más portable que usar funciones propias de MySQL.

### Entre los tres

- [ ] **Acuerdos del primer día:** llenar la tabla de la sección 5 con los nombres exactos (antes de escribir código).
- [ ] Un documento único con la justificación de **a), b) y c)**, donde cada requerimiento tiene su párrafo (quién lo escribe está arriba).
- [ ] Capturas de pantalla: una prueba por requerimiento (ver sección 7).
- [ ] Archivo de entrega: código de **todas** las clases en un solo archivo de texto, al final y cuando todo funcione.

---

## 5. Nombres acordados (llenar entre los tres antes de programar)

| Qué | Nombre acordado |
|---|---|
| Base de datos | |
| Tabla de clientes | |
| Tabla de equipos | |
| Tabla de alquileres | |
| Tabla de tipos (si se usa) | |
| Columna del documento | |
| Columna de disponibilidad | |
| Columna de devolución | |
| Valores guardados para el tipo (uno por clase) | |
| Nombres de las clases del modelo | |
| Paquetes | `models`, `controllers`, `services`, `views` |

---

## 6. Orden de trabajo sugerido

1. **Angel** publica el script SQL y el `DatabaseConnector` (los otros dos esperan los nombres).
2. **Leo** hace la jerarquía de equipos; **Dan** hace `Cliente`. Los dos avanzan en paralelo.
3. Cada uno hace su controlador, **un método a la vez** (registrar primero).
4. **Angel** integra los alquileres usando `Equipo` y `Cliente`.
5. **Leo** arma `MainView` cuando existan los controladores.
6. Prueba conjunta con XAMPP prendido, un caso por requerimiento.
7. Capturas y documento de justificación.
8. Archivo único y entrega.

---

## 7. Pruebas por requerimiento (una captura cada una)

| Req. | Qué probar | Quién |
|---|---|---|
| 1 | Alquilar un equipo y ver que alquiler y equipo coinciden; simular un fallo y ver qué pasa | Angel |
| 2 | Intentar alquilar un equipo que ya está fuera: debe rechazarlo | Angel |
| 3 | Buscar `ana`, buscar `%`, buscar texto vacío | Dan |
| 4 | Reporte de facturación por tipo + lista de pendientes con nombres | Leo y Dan |
| 5 | Consultar el mismo documento varias veces seguidas (y mostrar el índice en el script) | Dan |
| 6 | Mostrar dónde se agregaría un dron y que no hay que tocar el resto | Leo |

---

## 8. Cómo trabajar en GitHub sin pisarnos

- Antes de empezar: `Git → Pull` en IntelliJ.
- Cada uno edita **solo sus archivos**. Si hay que tocar uno de otro, avisar antes.
- Commits chicos y seguidos con mensaje claro (por ejemplo, "EquipaYa: buscar cliente por nombre") y luego `Push`.
- Si IntelliJ avisa de un conflicto, **no elegir a ciegas**: llamar al dueño del archivo.
- No subir `.idea` ni `out`.

---

## 9. Antes de avisar que está listo, revisar entre los tres

- [ ] Compila todo junto, no solo cada archivo por separado, y hay **una sola** clase `DatabaseConnector`.
- [ ] El script crea la base y las tablas desde cero, con datos en todas las tablas, y funciona en una computadora limpia.
- [ ] No se usó nada de la semana 12 (DAO, transacciones).
- [ ] Ningún `Scanner` se rompe si se escribe una letra en vez de un número; el `Scanner` se cierra al final.
- [ ] Ningún valor del usuario va pegado al SQL; todo con `?`.
- [ ] Cada método avisa si funcionó o si no encontró nada, y revisa las filas afectadas.
- [ ] Las reglas de cobro se releyeron una por una (5 días, mínimo 2 días, 15 %).
- [ ] El menú tiene opción de salida dedicada y no se cae con opciones inválidas.
- [ ] Cada requerimiento tiene su párrafo de justificación y su captura.
- [ ] Los puntos a) y b) tienen su justificación escrita, incluyendo "por qué no la otra opción" en abstracta vs interfaz.
- [ ] El archivo de texto único tiene el código de **todas** las clases.
