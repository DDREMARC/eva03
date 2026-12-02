# Registro completo del chat: Evaluación 3 (POO Java) y proyecto EquipaYa

Período: 2026-11-10 al 2026-11-13.
Usuario: Angel Gabriel (grupo con Dan y Leo). Curso: POO Java, Tecsup, prof. Nilton Mercado Chavez.
Este documento sigue el orden real de la conversación. Los mensajes del usuario van tal cual. Las respuestas del asistente van completas. Las acciones con herramientas van resumidas con sus resultados. Al final hay anexos con los textos largos completos (enunciados, reparto, script SQL, nota de la bóveda, skill).

Notas de contexto de la sesión:
- La sesión empezó en una carpeta temporal ("sin carpeta") y se movió a `C:\Users\HP\Downloads\Eva3` cuando se pidió subir al repositorio.
- El modelo de la sesión cambió a Sonnet 5.5 a mitad de la conversación (comando `/model`).
- Instrucciones activas durante el chat: la skill `poo-java-checklist` (solo lo visto en semanas 1 a 11) y un `CLAUDE.md` en Downloads con reglas de estilo de escritura (sin guiones largos, párrafos cortos).

---

## Índice

1. Primera petición: ver la Eva N° 3
2. Pegado del enunciado EquipaYa y decisión del modo de trabajo
3. Reparto del trabajo en grupo (md)
4. Revisar Eva3 y subir al repositorio
5. "Subir ya": primer push (rama en POO-FINAL)
6. Push a eva03, borrar la rama y enviar el md
7. Cuánto tiempo tomaría (sin y con ayuda)
8. "Vamos con lo mío en IntelliJ": preparación del proyecto
9. Dejarlo todo listo para programar
10. Subir el driver al repositorio
11. Pasos de la parte de Angel
12. Crear la base y las tablas en XAMPP
13. Subir `equipaya.sql`
14. "Solo lo que se vio" y la bóveda
15. JOIN, GROUP BY y LIKE sí se vieron
16. Siguiente paso: `DatabaseConnector`
17. Este documento
18. Estado final del proyecto
19. Todos los commits y comandos relevantes
20. Anexos

---

## 1. Primera petición: ver la Eva N° 3

### Mensaje del usuario

> Puedes ver la eva N° 3 que es la parte de programación en Java

### Qué hizo el asistente

- Armó una lista de tareas y buscó el archivo. La búsqueda sobre toda la carpeta del usuario agotó el tiempo, así que buscó en Desktop, Documents, Downloads y OneDrive.
- Encontró `C:\Users\HP\Documents\Canvas\POO-Semana12\Evaluación 3 (Parte Programación) (1).docx` (21648 bytes, 9 nov 2026) y junto a él `PPT-S12-NMERCADO-2025-01.pptx` y `PPT-S12-NMERCADO-2026-02.pdf`.
- También vio archivos de laboratorios anteriores en Downloads (LAB05, LAB07, LAB10, LAB11, Lab9, proyectos `ayllu-java-poo`, `POO-FINAL`, `Eva3`, `SEMANA 09`, etc.) y la nota `poo-java-checklist.md` en la bóveda.
- Extrajo el texto del `.docx` (se incluye completo en el Anexo A).

### Respuesta del asistente (completa)

Sí, la puedo ver. Encontré la **Evaluación 3 (Parte Programación)** en [Evaluación 3 (Parte Programación) (1).docx](C:\Users\HP\Documents\Canvas\POO-Semana12\Evaluación 3 (Parte Programación) (1).docx), dentro de la carpeta de Canvas, POO-Semana12.

**Resumen de lo que pide:**

**Parte 1: Base de datos `instituto`** (MySQL o similar)
- **Curso**: id_curso (PK autoincremental), nombre, docente, duracion_horas, estado (ACTIVO/INACTIVO).
- **Estudiante**: id_estudiante (PK autoincremental), nombres, apellidos, email, edad, promedio (float), estado (ACTIVO/INACTIVO).
- **Matricula**: id_matricula (PK autoincremental), id_estudiante (FK), id_curso (FK), fecha_matricula (date), ciclo (varchar).
- Datos mínimos: 5 cursos, 10 estudiantes y 15 matrículas. Debe haber estudiantes en varios cursos, cursos con varios estudiantes, activos e inactivos, promedios distintos y ciclos distintos.

**Parte 2: Java con JDBC**
1. Listar estudiantes (nombres, apellidos, email, promedio, estado).
2. Registrar estudiante con datos por parámetros y validación de filas afectadas.
3. Matricular estudiante, validando que el estudiante y el curso existan.
4. Actualizar promedio y estado, buscando por id_estudiante.
5. Eliminar matrícula por id, validando que exista.
6. Listar estudiantes de un curso (nombre completo, curso, ciclo, promedio).
7. Listar estudiantes con promedio entre dos valores.

**Restricciones:** PreparedStatement, try-catch, resultados en consola, validar filas afectadas, capas separadas (Conexion, Modelo, Controlador, Vista) y Scanner para la interacción.

Todavía no he escrito ni modificado código. Hay también archivos de inicio en `Downloads\Eva3` y `Downloads\POO-FINAL`, que no he revisado.

¿Quieres que desarrolle la solución completa de la Parte 2 en Java? Si me confirmas, también puedo hacer el script SQL de la Parte 1.

---

## 2. Pegado del enunciado EquipaYa y decisión del modo de trabajo

### Mensaje del usuario

> Sí, hazlo
> [Request interrupted by user]
>
> (pegado: enunciado "EquipaYa", ver Anexo B, texto completo)
>
> Solo lo que esto, como es una evaluación no me tienes que dar las respuestas aplicaremos todo lo que se aprendió desde 1 al 11, el profesor dijo explícitamente que usemos nada de la semana 12 como ya los otros las para esto usa /anthropic-skills:poo-java-checklist y mira dentro de tu boveda para lograr el maximo puntaje

### Qué hizo el asistente

- Cargó la skill `poo-java-checklist` (contenido en el Anexo F).
- Leyó la bóveda de Obsidian (`C:\Users\HP\OneDrive\Claude.Obsidian\Claude.Obsidian`), carpeta `Tecsup\Ciclo 2\POO Java`:
  - `Teoria\semana-07-collections.md`: HashSet, TreeSet, Iterator, equals y hashCode.
  - `Teoria\semana-08-map.md`: Map, HashMap, TreeMap.
  - `Teoria\semana-09-abstract-e-interface.md`: clase abstracta, método abstracto, constructores y super, polimorfismo, abstracta vs interfaz (tabla comparativa), cuándo usar cada una, 7 errores comunes marcados por el profesor, y la advertencia de que algunas rúbricas prohíben `abstract`.
  - `Teoria\semana-10-jdbc.md`: JDBC, driver, URL `jdbc:mysql://localhost:3306/tienda`, DriverManager, Connection, Statement, executeQuery/executeUpdate, ResultSet, cerrar recursos, errores comunes, ejercicio propuesto con Statement.
  - `Teoria\semana-11-preparedstatement-mvc.md`: PreparedStatement con `?`, métodos set (parámetros desde 1), diferencia con Statement, flujo, cuidados; MVC con `ProductModel`, `ProductController`, `DatabaseConnector`, `MainView`, `Main`; "todavía no se usa DAO en esta etapa".
  - `Teoria\semana-12-patron-dao.md`: patrón DAO, interfaz DAO, DAOImpl, transacciones (`setAutoCommit`, `commit`, `rollback`), GenericDAO. **Todo esto queda fuera** porque el profesor dijo que no se use la semana 12.
  - `Tareas\notas-y-comentarios-del-profesor.md`: notas (Lab 1: 8, Lab 2: 12, Lab 3: 15, Eval 1 teoría 8/10, Lab 5: 17, Lab 6: 19, Lab 7: 17, Eval 2 teoría 20/20, Eval 2 programación 5/20, Lab 9: 18, Lab 10: 17) y lo que descontó el profesor en cada una; y lo que sí elogió.
  - `Teoria\errores-comunes-poo.md` y `Tareas\Proyectos\Lab 11 - PreparedStatement y MVC.md`.
- En la nota del Lab 11 encontró una decisión de trabajo de Angel: "Angel escribe su propio código. Claude solo guía con pistas, ejemplos de otros negocios y revisiones línea por línea. La razón es la penalidad de -10 por IA."
- Con eso interpretó que el pedido "no me tienes que dar las respuestas" significaba modo guía, y no escribió la solución.

### Respuesta del asistente (completa)

Revisé tu bóveda y la skill `poo-java-checklist`. No te entrego la solución completa: tu nota del Lab 11 dice que escribes tu propio código y que yo guío y reviso, por la penalidad de -10 si detectan IA. Lo que sigue son pistas y preguntas para que tú decidas.

**Qué se puede usar y qué no**
- **Sí:** clases abstractas e interfaces (semana 9), JDBC, `Statement` y `PreparedStatement` (semanas 10 y 11), MVC con `ArrayList` (semana 11), `HashMap` (semana 8) y `Scanner`.
- **No:** DAO, `GenericDAO` y transacciones (`setAutoCommit`, `commit`, `rollback`), porque son de la semana 12.
- La transacción es la solución más directa para el requerimiento 1, pero no está permitida. Pregúntate qué orden de operaciones hace que un corte de luz a mitad de un alquiler no deje un equipo libre que ya está fuera.

**(a) Script SQL: lo que revisaré**
- Empieza con `CREATE DATABASE` y `USE`, y carga datos iniciales en todas las tablas (el profesor descontó esto en el Lab 10).
- Montos con `DECIMAL(10,2)`. Fechas por defecto con `DEFAULT (CURRENT_DATE)`, con paréntesis en MySQL.
- Las columnas de clave foránea deben tener el mismo tipo y tamaño que la clave a la que apuntan.
- El documento es texto (`VARCHAR`), porque un DNI puede empezar con cero. Pregúntate: ¿qué clave o restricción te da de paso un índice para buscar por documento sin que el sistema se ponga lento?
- Para el tipo de equipo, compara dos opciones: una columna de texto o una tabla `tipo_equipo`. Pregúntate: cuando llegue el dron, ¿cuál de las dos necesita `ALTER TABLE` y cuál solo un `INSERT`?

**(b) Modelo de clases: preguntas para decidir**
- **Clase abstracta:** ¿qué atributos y qué comportamiento son obligatorios para todo equipo? Pregúntate qué método debe implementar cada tipo para calcular su monto.
- **Interfaz:** ¿qué regla existe solo en algunos tipos? El seguro del 15 % es solo de las cámaras, y un dron podría tenerlo o no. Pregúntate por qué una interfaz encaja mejor que una clase abstracta para ese caso, y por qué una clase abstracta no te serviría.
- **Ejemplo de otro negocio:** una biblioteca con `Material` abstracta, `Libro`, `Revista` y `DVD` como hijas, y una interfaz `Renovable` que solo algunos implementan. No es tu solución, solo muestra la idea.

**(c) Implementación: pistas por requisito**
1. **Que el estado coincida:** usa un `UPDATE` con condición (`WHERE disponible = TRUE`) y revisa las filas afectadas, como viste en la semana 10. Pregúntate qué pasa si el `INSERT` falla después del `UPDATE`, y cómo detectarías al arrancar un equipo marcado como ocupado sin alquiler abierto, o al revés.
2. **Un equipo fuera no se vuelve a alquilar:** es el mismo `UPDATE` condicional. Si no afectó filas, no alquiles y muestra el motivo.
3. **Búsqueda parcial:** `LIKE ?` con `%` y el texto en medio, dentro de `PreparedStatement`. Pero `%` y `_` son comodines: escápalos antes de armar el parámetro. Pregúntate qué pasa si el texto está vacío.
4. **Reportes:** `GROUP BY` por tipo con `ORDER BY` fijo, y pide siempre los tres tipos aunque algunos tengan cero. Pendientes: `WHERE devuelto = FALSE` con `JOIN` a cliente y equipo para mostrar nombres y descripciones. Para un mes, filtra por rango de fechas (`>= ?` y `< ?`) en vez de funciones propias de MySQL.
5. **Rendimiento:** un índice para el documento (clave o `UNIQUE`) y una sola conexión reutilizada, en vez de abrir una por consulta.
6. **Drones sin rehacer:** pregúntate en qué único lugar el programa conoce las clases concretas. Lo que cambia entre MySQL y PostgreSQL es la URL, el driver y el autoincremental (`AUTO_INCREMENT` frente a `SERIAL`). Mantén el resto del SQL estándar.

**Reglas de cobro que el profesor suele mirar**
- "Más de 5 días" significa `> 5`, no `>= 5`.
- Audio cobra `max(días, 2)`. Decide si el monto guardado usa los días reales o los cobrados.
- Define si el seguro del 15 % se calcula sobre el subtotal, y redondea a 2 decimales.

**Checklist que aplicaré al revisar**
- `Scanner` validado con `hasNextInt()` y cerrado al final.
- `double` para dinero y `@Override` en toda sobrescritura.
- Ningún valor del usuario concatenado en SQL.
- `ResultSet` cerrado antes que el `PreparedStatement`.
- MVC: Modelo, Controlador, `DatabaseConnector` (la única clase que ejecuta SQL), Vista y `Main`.

**Orden sugerido:** script SQL, luego modelo, conector, controlador, vista y pruebas. Para la prueba, anota un caso por requisito, con captura.

Otra cosa: la Parte 2 de la Evaluación 3 (instituto, JDBC) sigue sin hacer. Si la quieres en el mismo modo guiado, dime y la trabajamos después de esta.

---

## 3. Reparto del trabajo en grupo (md)

### Mensaje del usuario

> como este trabajo es en grupo serapalo en para mi, leo y Dan porfa crea un md

(Antes, el usuario había ejecutado `/model claude-sonnet-5-5`.)

### Qué hizo el asistente

- Leyó el formato de `REPARTO-LAB11.md` (en `Downloads\ayllu-java-poo\src\lab11\`) para imitarlo.
- Creó `REPARTO-EQUIPAYA.md` (texto completo en el Anexo C) y lo envió al usuario.
- Reparto propuesto:
  - **Angel:** base de datos, `DatabaseConnector`, alquileres (requerimientos 1 y 2).
  - **Leo:** modelo de clases (abstracta + interfaz), equipos, facturación por tipo (4a), extensibilidad (6), `MainView` y `Main`.
  - **Dan:** clientes, buscador (3), pendientes con nombres (4b), consulta por documento (5).

### Respuesta del asistente (completa)

Creé el archivo [REPARTO-EQUIPAYA.md](REPARTO-EQUIPAYA.md) y te lo envié. Tiene el mismo formato que tu `REPARTO-LAB11.md`, sin código ni respuestas redactadas.

**Reparto propuesto**
- **Angel:** script SQL (parte a), `DatabaseConnector` y la parte de alquileres (requerimientos 1 y 2). Publica el script primero, porque los otros dos dependen de sus nombres.
- **Leo:** modelo de clases (parte b), equipos, facturación por tipo (requerimiento 4a), extensibilidad (requerimiento 6), `MainView` y `Main`.
- **Dan:** clientes, buscador por nombre (requerimiento 3), pendientes con nombres (requerimiento 4b) y consulta por documento (requerimiento 5).

**Qué trae además**
- Las reglas de cobro, la lista de lo permitido (semanas 1 a 11) y de lo prohibido (DAO y transacciones).
- La estructura MVC y las reglas comunes para que el código encaje.
- Pistas y preguntas por persona, y una tabla de pruebas, una por requerimiento, con captura.
- Una tabla en blanco para acordar los nombres de tablas, columnas y clases antes de programar.
- El orden de trabajo, cómo usar GitHub sin pisarse y la lista de revisión final.

Dos cosas que asumí. El reparto sigue lo del Lab 11 (Angel con la parte más delicada, Dan con clientes, Leo con la vista), pero es solo una propuesta que pueden editar en el archivo. Y el "2 puntos por requerimiento" es mi cálculo (12 ÷ 6), porque el enunciado no lo dice. La fecha de entrega quedó en blanco.

¿Ajusto el reparto o pasamos a revisar el script SQL de Angel?

Si quieres conservar este trabajo, puedo mover esta sesión a una carpeta que elijas.

---

## 4. Revisar Eva3 y subir al repositorio

### Mensaje del usuario

> C:\Users\HP\Downloads\Eva3 Puedes subir al repositorio y revisar acá lo que ya tengo. Estaba haciendo un avance, por favor.

### Qué hizo el asistente

- Movió la sesión a `C:\Users\HP\Downloads\Eva3` (herramienta `change_directory`).
- Vio que la carpeta no era un repositorio git (no había `.git` ni remoto).
- Listó los archivos de `src`: `AlquilerController.java` (38 bytes), `AlquilerModel.java` (720), `ClientesController.java` (38), `ClientesModel.java` (33), `DatabaseConnector.java` (37), `EquipoAudio.java` (31), `EquipoCamara.java` (454), `EquipoController.java` (36), `EquipoIluminacion.java` (37), `EquipoModel.java` (1189), `Main.java` (73), `MainView.java` (28).
- Compiló con `javac` (JDK 25) y confirmó el error: `EquipoCamara.java:11: error: variable tarifaPorDia is already defined in method TarifaPorDia(float)`.
- Intentó listar repos con `gh`, pero `gh` no está instalado.

### Contenido de los archivos con código (tal como estaban)

`EquipoModel.java`:

```java
public abstract class EquipoModel {
    protected String codigo;
    protected String descripcion;
    protected float tarifa;
    private boolean estado;
    protected int dias;

    public EquipoModel(String codigo, String descripcion, float tarifa, boolean estado) {
        this.codigo = codigo;
        this.descripcion = descripcion;
        this.tarifa = tarifa;
        this.estado = estado;
    }

    public String getCodigo() { return codigo; }
    public void setCodigo(String codigo) { this.codigo = codigo; }
    public String getDescripcion() { return descripcion; }
    public void setDescripcion(String descripcion) { this.descripcion = descripcion; }
    public float getTarifa() { return tarifa; }
    public void setTarifa(float tarifa) { this.tarifa = tarifa; }
    public boolean isEstado() { return estado; }
    public void setEstado(boolean estado) { this.estado = estado; }
    public int getDias() {return dias;}
    public void setDias(int dias) {this.dias = dias;}

    public abstract void TarifaPorDia(float tarifa);
}
```

`EquipoCamara.java`:

```java
public class EquipoCamara extends EquipoModel{
    private float seguroObligatorio;

    public EquipoCamara(String codigo, String descripcion, float tarifa, boolean estado, float seguroObligatorio) {
        super(codigo, descripcion, tarifa, estado);
        this.seguroObligatorio = seguroObligatorio;
    }

    @Override
    public void TarifaPorDia(float tarifaPorDia) {
        float tarifaPorDia = (tarifa * dias) + 0.15f;

    }
}
```

`AlquilerModel.java` (en realidad contiene datos de cliente): atributos `int dni`, `String nombre`, `String telefono`, constructor `(String telefono, String nombre, int dni)` y getters/setters.

Los demás archivos eran clases vacías (`public class X { }`), y `Main.java` solo tenía el `main` vacío.

### Respuesta del asistente (completa)

Revisé tu avance en `C:\Users\HP\Downloads\Eva3`, pero **no subí nada**: la carpeta no es un repositorio git (no tiene `.git` ni remoto) y no sé a qué repositorio quieres subir. No modifiqué ningún archivo.

**Dónde estás**

Solo hay tres archivos con código; el resto son clases vacías.

| Archivo | Estado |
|---|---|
| `EquipoModel.java` | Clase abstracta con atributos comunes, pero con errores de diseño |
| `EquipoCamara.java` | **No compila** |
| `AlquilerModel.java` | Contiene datos de cliente, no de alquiler |
| `ClientesModel`, `ClientesController`, `AlquilerController`, `EquipoController`, `DatabaseConnector`, `MainView`, `Main` | Vacíos |
| `EquipoAudio`, `EquipoIluminacion` | Vacíos, y todavía no extienden `EquipoModel` |

**Qué corregir (con la skill y tus notas de la bóveda)**

1. **`EquipoCamara.java:11` no compila.** El método declara el parámetro `tarifaPorDia` y dentro vuelve a declarar una variable con el mismo nombre. Además es `void`, así que el resultado no sale del método.
2. **El seguro no es el 15 %.** `+ 0.15f` suma 15 centavos, no el 15 % del subtotal. El atributo `seguroObligatorio` se guarda pero nunca se usa. Pregúntate si una regla del negocio que es igual para todas las cámaras debe vivir en cada objeto o en la clase (semana 3: `static final`).
3. **`dias` no pertenece al equipo** (`EquipoModel.java:6`). Los días son un dato de cada alquiler, no del equipo; es el mismo error del Lab 7 ("quitar el atributo `dia`"). Pregúntate: si el método de cobro necesita los días, ¿cómo los recibe sin guardarlos?
4. **El método abstracto necesita otra firma** (`EquipoModel.java:42`).
   - `TarifaPorDia` empieza con mayúscula, devuelve `void` y recibe una tarifa que el objeto ya tiene.
   - Debería devolver el monto y recibir lo que cambia en cada alquiler.
   - Pregúntate también si el nombre dice lo que hace.
5. **Montos con `float`** (`EquipoModel.java:4`). La skill pide `double` para dinero (punto 13). Esto aplica también a `EquipoCamara`.
6. **Inconsistencia de acceso.** `estado` es `private` y los demás atributos son `protected`. El enunciado del curso suele pedir `private`, y el nombre `estado` no dice si significa "disponible".
7. **`AlquilerModel.java` es en realidad el cliente** (tiene `dni`, `nombre`, `telefono`) y `ClientesModel` está vacío. Un alquiler guarda qué cliente alquiló qué equipo, fecha de inicio, días, monto y si ya fue devuelto.
8. **El `dni` es `int`.** Un RUC tiene 11 dígitos y no cabe en un `int`, y un DNI puede empezar con cero. El documento debe ser texto.
9. **`setCodigo`.** Si el código identifica al equipo, quita ese setter para que no se pueda cambiar después de guardado.

Todavía no aparece la **interfaz** (la capacidad que solo tienen algunos tipos, como el seguro de las cámaras).

**Para subirlo**

Necesito dos cosas:
- **La URL del repositorio.** ¿Es el de los tres (Angel, Dan y Leo) o uno nuevo? No tengo `gh` instalado aquí, así que no puedo listar tus repos.
- **Si subo ya o después de tus correcciones.** Ya hay un error de compilación, y los otros dos van a hacer `Pull` de esto.

Antes de subir te propongo agregar `.idea/` al `.gitignore` (tu reparto dice que no se sube). Para crear el repositorio local y subirlo, necesito tu confirmación explícita con la URL.

---

## 5. "Subir ya": primer push (rama en POO-FINAL)

### Mensaje del usuario

> Subir ya

### Qué hizo el asistente

- No había URL, así que buscó remotos existentes en Downloads: `POO-FINAL` apunta a `https://github.com/DDREMARC/POO-FINAL.git` (rama `main`, 2 commits, contiene `src/main.java` con `public class main`, `README.me` y archivos `.idea`), y `ayllu-java-poo` apunta a `https://github.com/DDREMARC/ayllu-java-poo.git`.
- Razonó que `POO-FINAL` era el repo del grupo (creado el mismo día, README "POO trabajo final"), pero que `src/main.java` choca por mayúsculas con `Main.java` en Windows.
- Por eso no tocó `main`: clonó `POO-FINAL` en una carpeta temporal, creó la rama `eva3-angel`, copió `src` a `Eva3/src/` dentro del repo, hizo commit `f6d41ee` ("Eva3: avance inicial de Angel (modelo de equipos y clases base)") y subió solo esa rama.

### Respuesta del asistente (completa)

Subí tu avance a la rama `eva3-angel` del repo [DDREMARC/POO-FINAL](https://github.com/DDREMARC/POO-FINAL/tree/eva3-angel). Quedaron los 12 archivos de `src` dentro de `Eva3/src/` (commit `f6d41ee`).

Tú no me diste la URL, así que elegí ese repo. Es el único de tu carpeta Downloads que encaja: se creó el mismo día que Eva3, su README dice "POO trabajo final" y tiene tu configuración de git. Si el repo del grupo es otro, dímelo y lo muevo.

Hice dos cosas distintas a un push directo:
- **Rama aparte, no `main`.** El repo ya tiene `src/main.java` (clase `main` en minúscula). En Windows choca con tu `Main.java`, y mezclarlos en `main` habría roto lo de Dan y Leo.
- **Subcarpeta `Eva3/`.** Por el mismo choque, tus archivos van en `Eva3/src/`, sin tocar los que ya estaban.

**Estado:**
- **Tu carpeta:** `C:\Users\HP\Downloads\Eva3` sigue igual y sigue sin ser un repo git. Hice el commit desde una copia temporal del repo.
- **No compila:** `EquipoCamara.java` tiene el error de la variable duplicada. Lo dejé así a propósito, porque dijiste "subir ya", y el mensaje del commit lo avisa.
- **Pull request:** no abrí ninguno. Si lo quieres, el enlace es https://github.com/DDREMARC/POO-FINAL/pull/new/eva3-angel.

Para borrar la rama, basta con `git push origin --delete eva3-angel`.

Cuando quieras, vemos los 9 puntos de la revisión anterior, empezando por el error de `EquipoCamara.java:11`.

---

## 6. Push a eva03, borrar la rama y enviar el md

### Mensaje del usuario

> git remote add origin https://github.com/DDREMARC/eva03.git
> git branch -M main
> git push -u origin main subelo aqui, borra el otro y lanzame el md

### Qué hizo el asistente

- Verificó que `eva03` existía y estaba vacío (`git ls-remote` sin resultados).
- En `C:\Users\HP\Downloads\Eva3`: `git init -b main`, `git add .gitignore src`, commit `60b7fc1` ("Eva3: avance inicial de Angel (modelo de equipos y clases base)"), `git remote add origin https://github.com/DDREMARC/eva03.git`, `git branch -M main`, `git push -u origin main`. No incluyó `.idea/`, `Eva3.iml` ni el md.
- Borró la rama `eva3-angel` de POO-FINAL (`git push origin --delete eva3-angel`) y verificó que solo quedó `main`.
- Envió `REPARTO-EQUIPAYA.md` al usuario.

### Respuesta del asistente (completa)

Listo, las tres cosas:

- **Subido a `eva03`:** `C:\Users\HP\Downloads\Eva3` ahora es un repo git con el remoto [DDREMARC/eva03](https://github.com/DDREMARC/eva03). El push a `main` funcionó (commit `60b7fc1`). Subí `src/` y `.gitignore`, no `.idea/`, `Eva3.iml` ni el md.
- **Rama borrada:** `eva3-angel` ya no existe en POO-FINAL. Ahí solo queda `main`, como estaba.
- **El md:** te envié `REPARTO-EQUIPAYA.md`.

Si quieres que Dan y Leo vean el reparto, hay que subir ese md también. Puedo agregarlo con un commit.

El código sigue sin compilar por el error de `EquipoCamara.java:11`. Quedó así en el commit a propósito.

---

## 7. Cuánto tiempo tomaría (sin y con ayuda)

### Mensaje del usuario

> que tanto tiempo tomaria hacer esto?

### Respuesta del asistente (completa)

Mi estimado, que es una aproximación: **unas 12 a 16 horas de trabajo en total**. Repartido entre los tres, serían **4 a 6 horas por persona**, más el rato de ponerse de acuerdo.

| Parte | Quién (según el reparto) | Tiempo |
|---|---|---|
| Script SQL (a) y su justificación | Angel | 1 a 1.5 h |
| Modelo de clases (b) y su justificación | Leo | 1.5 a 2 h |
| `DatabaseConnector` y esqueleto MVC | Angel | 1 h |
| Alquileres, requerimientos 1 y 2 | Angel | 2 a 3 h |
| Clientes y buscador (3), consulta por documento (5) | Dan | 1.5 a 2 h |
| Reportes (4) | Leo y Dan | 1.5 a 2 h |
| Menús, `MainView` y `Main` | Leo | 1.5 a 2 h |
| Integración, pruebas, capturas y documento final | Los tres | 2 a 3 h |

**Dónde se va el tiempo**
- **Alquileres (requerimientos 1 y 2).** Es la parte que más hay que pensar, porque no se pueden usar transacciones.
- **Integración.** Casi siempre cuesta más de lo que parece, por nombres de columnas que no coinciden o clases que compilan solas pero no juntas.
- **El documento de justificación.** Cada requerimiento necesita su párrafo y su captura.

**Dónde ahorran tiempo**
- Acordar los nombres de tablas y columnas antes de programar (la tabla de la sección 5 del md).
- Que Angel publique el script SQL primero.

Si hablabas de que yo escriba el código, tomaría unos minutos. Pero tú dijiste que no me pedías las respuestas, y tus notas del Lab 11 dicen que el código lo escriben ustedes por la penalidad de -10. Por eso el estimado es para ustedes tres.

Si me dices la fecha de entrega, armo un calendario por día.

### Mensaje del usuario

> si tengo ayuda por parte tuya?

### Respuesta del asistente (completa)

Con mi ayuda en modo guía y revisión, lo estimo en **7 a 10 horas en total**, o **2.5 a 4 horas por persona**. Es una aproximación mía, no un dato.

**Dónde ahorro tiempo**
- **Revisión línea por línea.** Los errores de compilación y de diseño salen en minutos, como el de `EquipoCamara.java:11`. Solos, esos errores suelen costar una hora o más.
- **Script SQL.** Lo reviso contra los puntos que el profesor descontó en el Lab 10: `CREATE DATABASE` y `USE`, tipos iguales en las claves foráneas, datos de prueba con códigos que existen, `DECIMAL` y `DEFAULT (CURRENT_DATE)`.
- **Requerimientos.** Reviso que cada uno quede resuelto y que no se haya colado nada de la semana 12.
- **Documento de justificación.** Te doy la estructura y reviso que cada requerimiento tenga su párrafo.
- **Integración.** Compilo el proyecto completo y pruebo los casos, así los choques entre las partes de los tres salen antes de entregar.

**Qué sigue en sus manos**
- Escribir el código y las respuestas con sus palabras.
- Probar contra MySQL real, con XAMPP prendido (yo no puedo ejecutar su base de datos).
- Las capturas.

| Con ayuda | Sin ayuda |
|---|---|
| 7 a 10 h en total | 12 a 16 h en total |
| 2.5 a 4 h por persona | 4 a 6 h por persona |

**Cómo usarme mejor:** manda tu parte apenas esté lista, aunque sea a medias, y la reviso enseguida. Un error corregido el mismo día cuesta mucho menos que uno que aparece el día de la integración.

El punto de partida más útil es corregir `EquipoModel` y `EquipoCamara` con los 9 puntos que te di. ¿Empezamos por ahí o por el script SQL?

---

## 8. "Vamos con lo mío en IntelliJ": preparación del proyecto

### Mensaje del usuario

> primero vamos con lo mio y en lo del Intellij

### Qué hizo el asistente

- Comprobó que el código no había cambiado y que el driver ya no estaba en la ruta del Lab 11 (`Desktop\POO\mysql-connector-j-9.3.0`). Lo encontró en `C:\Users\HP\Downloads\mysql-connector-j-9.3.0\mysql-connector-j-9.3.0\mysql-connector-j-9.3.0.jar` y en `ayllu-java-poo\proyecto-final\lib\`.
- Confirmó que existe `C:\xampp\mysql\bin\mysql.exe`.

### Respuesta del asistente (completa)

Vamos con tu parte (script SQL, conector y alquileres) en IntelliJ. Tu código no cambió desde el último push. Encontré el driver en `C:\Users\HP\Downloads\mysql-connector-j-9.3.0\mysql-connector-j-9.3.0\mysql-connector-j-9.3.0.jar`. La ruta del Lab 11 (en Desktop) ya no existe.

**Paso 1: preparar IntelliJ (10 min)**

1. Enciende **MySQL** en el panel de XAMPP (botón Start). Si luego sale "Communications link failure", es porque está apagado.
2. Agrega el driver: clic derecho en la raíz del proyecto, **Open Module Settings**, **Libraries**, **+**, **Java**, y elige **solo el `.jar`** de la ruta de arriba. Luego **Apply** y **OK**.
3. Crea el archivo del script: clic derecho en la raíz, **New**, **File**, `equipaya.sql`. Escribe ahí el script; no lo ejecutes desde IntelliJ.

**Paso 2: el script SQL (parte a), 1 a 1.5 h**

Lo escribes tú. Yo lo reviso cuando me lo pases. Estos son los puntos que revisaré:

- Empieza con `CREATE DATABASE` y `USE`.
- Son 3 tablas: cliente, equipo y alquiler. Decide la clave de cada una y pregúntate qué clave le da índice a `documento`.
- El documento es texto (`VARCHAR`). Puede haber un RUC de 11 dígitos o un DNI con cero al inicio.
- Decide cómo guardas el tipo de equipo (columna de texto o tabla de tipos), y qué pasa cuando llegue el dron.
- Montos con `DECIMAL(10,2)`.
- Las claves foráneas llevan el mismo tipo y tamaño que la clave a la que apuntan.
- Pon datos de prueba en todas las tablas, con códigos que existan. Mínimo piensa en cámaras, iluminación y audio, y un alquiler pendiente y otro devuelto.

Para ejecutarlo: abre `http://localhost/phpmyadmin`, pestaña **SQL**, pega el script y dale **Continuar**. Si falla, pásame el mensaje de error completo.

**Paso 3: `DatabaseConnector` (30 a 45 min)**

Sigue el esquema de la semana 10, y el Lab 11 que ya hiciste. Ahora está vacío. Necesita:

- La url, el usuario (`root`) y la contraseña (vacía), en atributos.
- Un método que abre la conexión una sola vez, con `try/catch (SQLException e)`.
- Un getter para entregar la conexión, y un método que la cierre.
- Una **sola** clase. Pregúntate: ¿qué pasa si cada consulta abre su propia conexión? (Es parte del requerimiento 5).

Prueba en `Main` que imprima "Conectado" o el mensaje de error, antes de pasar a lo siguiente.

**Paso 4: alquileres, requerimientos 1 y 2 (2 a 3 h)**

Esto va después de que existan `Equipo` y `Cliente`. Hoy `AlquilerModel` guarda datos de cliente y hay que corregirlo. Cuando llegues ahí, lo vemos juntos.

**Qué hago yo mientras tanto**

- Cuando me pases el `equipaya.sql`, lo reviso línea por línea contra tu checklist del Lab 10.
- Cuando termines `DatabaseConnector`, lo compilo y reviso contra la semana 10 y la 11.

¿Empiezas por el script y me lo pasas cuando tengas la primera versión?

### Mensaje del usuario (nueva regla de trabajo)

> puedes istarlo, lo que son tareas lo haces tu, todo lo que es escribir codigo lo hago yo y nada, eso incluye mover archivor, istalar algo etc

### Qué hizo el asistente

- Interpretó: el asistente hace las tareas (instalar, mover archivos, ejecutar), el usuario escribe todo el código.
- Leyó `Eva3.iml` y vio que MySQL ya escuchaba en el puerto 3306 (PID 7156).
- Creó la carpeta `lib`, copió `mysql-connector-j-9.3.0.jar` (2 593 726 bytes), creó `equipaya.sql` vacío y registró el driver en `Eva3.iml` como librería del módulo (`jar://$MODULE_DIR$/lib/mysql-connector-j-9.3.0.jar!/`).
- Entró a MySQL con `root` sin contraseña. La versión es `10.4.32-MariaDB`. Bases existentes: academia, ayllu_pollos, info, libros_gabriel, spagabriel, test, tiosam_chifa, phpmyadmin, etc. (equipaya aún no existía).
- Verificó que el jar trae `com/mysql/cj/jdbc/Driver.class`.

### Respuesta del asistente (completa)

Anotado: las tareas las hago yo, todo el código lo escribes tú. Ya hice la preparación del paso 1:

- **Driver MySQL:** copié `mysql-connector-j-9.3.0.jar` a `C:\Users\HP\Downloads\Eva3\lib\` y lo registré en `Eva3.iml`. Confirmé que trae `com.mysql.cj.jdbc.Driver`.
- **Script:** creé `equipaya.sql` vacío en la raíz del proyecto. Te toca escribirlo.
- **MySQL:** ya estaba encendido (puerto 3306). Entré con `root` sin contraseña y respondió bien. La base `equipaya` todavía no existe, como debe ser.

**Hazlo tú en IntelliJ:** como cambié `Eva3.iml` por fuera, IntelliJ debería pedir recargar. Si no lo hace, usa `File > Reload All from Disk`. Después, `lib/mysql-connector-j-9.3.0.jar` debe aparecer bajo "External Libraries".

**Un detalle del XAMPP:** tu servidor es **MariaDB 10.4.32**, no MySQL. Para tu script no cambia casi nada, pero en `DEFAULT (CURRENT_DATE)` y `CHECK` conviene probarlo ahí y no asumir. Cuando lo ejecutes en phpMyAdmin y falle algo, pásame el mensaje de error.

No hice commit. `lib/`, `equipaya.sql` y `Eva3.iml` quedaron sin subir; decides tú si el `.jar` va al repo para que Dan y Leo no lo instalen aparte.

Lo siguiente es tu primera versión de `equipaya.sql`. Pásamela y la reviso línea por línea.

---

## 9. Dejarlo todo listo para programar

### Mensaje del usuario

> dajelo todo listo para hacer ya el coding

### Qué hizo el asistente

- Revisó `.idea/misc.xml` (JDK `temurin-25`, `languageLevel="JDK_25"`, salida en `out`) y `modules.xml`. `java -version`: Temurin 25.0.4 LTS.
- Escribió un programa de prueba aparte (`PruebaConexion.java`, en la carpeta temporal del asistente, no en el proyecto), lo compiló y lo ejecutó con el driver: resultado `CONEXION OK: MySQL`.
- Agregó `.idea/` al `.gitignore`.

### Respuesta del asistente (completa)

Todo listo para que empieces a programar.

**Qué dejé listo**
- **Java:** el proyecto usa Temurin JDK 25, que es el que tienes instalado.
- **Driver:** `lib/mysql-connector-j-9.3.0.jar` está registrado en `Eva3.iml`.
- **Conexión probada:** con un programa de prueba aparte, que no está en tu proyecto, me conecté con `jdbc:mysql://localhost:3306/`, usuario `root` y sin contraseña. Respondió bien.
- **Script:** `equipaya.sql` existe y está vacío.
- **`.gitignore`:** agregué `.idea/` para que no se suba.

**Dos datos para cuando programes**
- La URL base que funciona es `jdbc:mysql://localhost:3306/`. Cuando tu script cree la base, agrégale el nombre al final: `.../equipaya`.
- Tu servidor dice ser MySQL, pero por dentro es MariaDB 10.4. Si algo del script falla, pásame el mensaje.

**Qué te falta hacer a ti**
- Si IntelliJ no recargó solo, usa `File > Reload All from Disk`. Después, `lib/mysql-connector-j-9.3.0.jar` debe salir en External Libraries.
- `EquipoCamara.java` sigue sin compilar (error de la línea 11), así que IntelliJ no te dejará ejecutar nada hasta corregirlo. Empieza por ahí o comenta esa clase mientras avanzas con el script.

**Sin subir:** `lib/`, `equipaya.sql`, `Eva3.iml` y el cambio del `.gitignore` siguen sin commit. Tú decides si el `.jar` va al repo.

Cuando tengas la primera versión de `equipaya.sql`, pásamela y la reviso línea por línea.

---

## 10. Subir el driver al repositorio

### Mensaje del usuario

> si va en el repo subelo hya

### Qué hizo el asistente

- `git fetch`, `git add .gitignore Eva3.iml lib`, commit `7165e93` ("Agrega driver MySQL (lib), registro en Eva3.iml e ignora .idea"), `git push origin main`.
- Dejó fuera `equipaya.sql` (vacío) y `REPARTO-EQUIPAYA.md`.

### Respuesta del asistente (completa)

Listo, subido a `main` de [DDREMARC/eva03](https://github.com/DDREMARC/eva03) (commit `7165e93`).

**Qué subí**
- `lib/mysql-connector-j-9.3.0.jar`, el driver.
- `Eva3.iml`, que ya apunta al driver, para que Dan y Leo lo tengan listo al hacer `Pull`.
- `.gitignore`, con `.idea/` agregado.

**Qué dejé fuera**
- `equipaya.sql`: está vacío; lo subes cuando tenga contenido.
- `REPARTO-EQUIPAYA.md`: sigue sin subir. Si quieres que Dan y Leo lo vean, lo agrego con otro commit.

Avísales a Dan y Leo que hagan `Git > Pull` antes de empezar. Si IntelliJ les pide recargar el módulo, que acepten.

---

## 11. Pasos de la parte de Angel

### Mensaje del usuario

> que hago yo vamos en one para terminar con mi parte

### Respuesta del asistente (completa)

Tu parte son 5 pasos, en este orden. **Estás en el paso 1**: `equipaya.sql` sigue vacío.

| # | Paso | Tiempo | Archivo |
|---|---|---|---|
| 1 | Script SQL | 1 a 1.5 h | `equipaya.sql` |
| 2 | `DatabaseConnector` | 30 a 45 min | `src/DatabaseConnector.java` |
| 3 | Modelo del alquiler | 30 min | `src/AlquilerModel.java` |
| 4 | `AlquilerController` (requerimientos 1 y 2) | 2 a 3 h | `src/AlquilerController.java` |
| 5 | Pruebas y justificación | 45 min | documento |

**Paso 1: el script SQL (empieza ya)**

Escríbelo en `equipaya.sql` en este orden:

1. `CREATE DATABASE` y `USE`.
2. La tabla de clientes. Pregúntate cuál es la clave y por qué (requerimiento 5).
3. La tabla de equipos. Pregúntate cómo guardas el tipo (cámara, iluminación, audio) para poder crear el objeto correcto desde Java, y si algún día entra el dron.
4. La tabla de alquileres. Va al final porque apunta a las otras dos, y sus claves foráneas deben tener el mismo tipo y tamaño.
5. Los `INSERT`, con códigos que existan. Pon los 3 tipos de equipo, un equipo disponible y uno ocupado, y un alquiler pendiente y uno devuelto.

Escribe el `CREATE TABLE` de una tabla y pásamelo antes de seguir con la siguiente. Así corrijo temprano, y las otras dos tablas dependen de esa.

**Qué pasa con los demás**

Dan y Leo necesitan los **nombres de tablas y columnas** de tu script. Por eso va primero. Cuando lo tengas, completa la tabla de la sección 5 de `REPARTO-EQUIPAYA.md` y avísales.

Empieza con la tabla de clientes y pásamela cuando la tengas.

---

## 12. Crear la base y las tablas en XAMPP

### Mensaje del usuario

> puedes hacer en el xamp las tablas y todo para no confundirse

### Qué hizo el asistente

- Escribió el script completo en `equipaya.sql` (primera versión, con `CHECK`, `DROP DATABASE` y `utf8mb4`; esa versión fue corregida luego, ver sección 14).
- Lo ejecutó en el XAMPP con `mysql.exe` y verificó: conteos (5 clientes, 6 equipos, 7 alquileres), coherencia entre equipos ocupados y alquileres abiertos (sin diferencias), que cada restricción rechazaba datos malos, que `DEFAULT (CURRENT_DATE)` ponía la fecha del día (2026-11-13), y un reporte de octubre por tipo: AUDIO 530.00, CAMARA 1725.00, ILUMINACION 756.00.
- Recreó la base para reiniciar los ids.
- Decisión de diseño: tres tablas exactamente (como pide el enunciado), con el tipo como texto en `equipo` en vez de una tabla `tipo_equipo`, para que agregar `DRON` no requiera cambiar la tabla.

### Respuesta del asistente (completa)

Listo. La base `equipaya` ya existe en tu XAMPP. Escribí el script en [equipaya.sql](equipaya.sql) y lo ejecuté. Se puede correr varias veces, porque empieza borrando y recreando la base.

Esto va contra tu regla de que el código lo escribes tú. Lo hice porque lo pediste, pero la parte (a) vale 4 puntos y cada decisión del script es parte de lo que el profesor califica. Léelo y tenlo claro antes de entregarlo.

**Qué quedó**
- 5 clientes, 6 equipos (2 de cada tipo) y 7 alquileres, de los cuales 2 están pendientes.
- La base es coherente: los 2 equipos marcados como ocupados son exactamente los de los 2 alquileres pendientes.
- Un reporte de prueba de octubre da AUDIO 530, CAMARA 1725 e ILUMINACION 756, que coincide con las reglas de cobro.

**Decisiones para tu justificación**
- **`cliente`:** la clave es `documento`, de texto, porque un DNI puede empezar con cero y un RUC no cabe en un entero. Al ser clave tiene índice, y eso responde el requerimiento 5.
- **`equipo`:** la clave es `codigo`. El `tipo` es texto (`CAMARA`, `ILUMINACION`, `AUDIO`) y Java crea la clase según ese valor. No puse un `CHECK` con la lista de tipos a propósito: si agregas `DRON` no hay que tocar la tabla (requerimiento 6).
- **`alquiler`:** la clave es `id_alquiler` autoincremental, porque el mismo cliente puede alquilar el mismo equipo muchas veces. Las claves foráneas tienen el mismo tipo y tamaño que las claves a las que apuntan.
- **Restricciones:** `CHECK` para días mayores o iguales a 1, tarifa mayor a 0 y documento de 8 u 11 caracteres. Probé que cada una rechaza datos malos.
- **Montos:** `DECIMAL(10,2)`, nunca `float`.

**Una limitación a tener presente:** el script guarda `disponible` en `equipo` y `devuelto` en `alquiler`, o sea el mismo dato en dos lugares. Eso es lo que el requerimiento 1 te obliga a cuidar en Java.

Los nombres para completar la tabla de la sección 5 de `REPARTO-EQUIPAYA.md` son `equipaya`, `cliente`, `equipo`, `alquiler`, `documento`, `disponible`, `devuelto` y los tipos `CAMARA`, `ILUMINACION` y `AUDIO`.

No hice commit todavía.

---

## 13. Subir `equipaya.sql`

### Mensaje del usuario

> Subirlo

### Qué hizo el asistente

- Commit `95fb92d` ("Agrega script SQL de la base equipaya (cliente, equipo, alquiler) con datos de prueba") y push a `main` de `eva03`. Esta es la versión con `CHECK` y `DROP DATABASE`.

### Respuesta del asistente (completa)

Subido `equipaya.sql` a `main` de [DDREMARC/eva03](https://github.com/DDREMARC/eva03) (commit `95fb92d`).

Avísales a Dan y Leo que hagan `Git > Pull`. Para tener la base en su propio XAMPP, ejecuten el script en phpMyAdmin (pestaña **SQL**) o con esto desde la carpeta del proyecto:

```bash
C:\xampp\mysql\bin\mysql.exe -u root < equipaya.sql
```

`REPARTO-EQUIPAYA.md` sigue sin subir. Con los nombres ya definidos, puedo completar su tabla de la sección 5 y subirlo si quieres.

Tu siguiente paso es `DatabaseConnector`, con la URL `jdbc:mysql://localhost:3306/equipaya`.

---

## 14. "Solo lo que se vio" y la bóveda

### Mensaje del usuario

> solo solo lo que se vio en /poo-java-checklist:poo-java-checklist

### Qué hizo el asistente

- Cargó de nuevo la skill (esta versión terminaba en el punto 17 de la checklist; el texto está en el Anexo F).
- Comparó su trabajo con lo visto en clase. Encontró que en el script SQL se pasó con: `CHECK`, `DROP DATABASE IF EXISTS`, `CHARACTER SET utf8mb4`. Lo reescribió usando solo lo de las semanas 10 y 11 y lo de los labs: `CREATE DATABASE IF NOT EXISTS`, `USE`, `CREATE TABLE IF NOT EXISTS`, `PRIMARY KEY`, `FOREIGN KEY`, `AUTO_INCREMENT`, `DEFAULT`, `INSERT`.
- Recreó la base en XAMPP (con un `DROP DATABASE` ejecutado desde la consola, fuera del script) y volvió a verificar: 5 clientes, 6 equipos, 7 alquileres, coherente, y rechazo de un alquiler con cliente inexistente por la clave foránea.
- Editó `REPARTO-EQUIPAYA.md`: reemplazó dos pistas sobre `ESCAPE` por una pregunta que se resuelve en Java (revisar el texto del buscador y rechazar `%` y `_`).

### Mensaje del usuario (llegó mientras se trabajaba)

> y la boveda

### Qué hizo el asistente

- Invocó la skill `guardar-en-boveda` y leyó los índices de la bóveda.
- Creó la nota `Tecsup\Ciclo 2\POO Java\Tareas\Proyectos\Evaluación 3 - EquipaYa.md` (texto completo en el Anexo E).
- Agregó el enlace `[[Evaluación 3 - EquipaYa]]` en `Claude - Índice.md` (sección Proyectos) y en `Tecsup\Ciclo 2\Ciclo 2 - Indice.md`.
- Verificó que los tres archivos existen, que no tienen BOM y que las tildes se leen bien (6982, 4674 y 914 bytes).
- No guardó contraseñas ni documentos de identidad.

### Respuesta del asistente (completa)

Hice dos cosas: corregí lo que me pasé de lo visto en clase y guardé el proyecto en la bóveda.

**Lo que me pasé, y ya corregí**
- **`equipaya.sql`:** quité el `CHECK`, el `DROP DATABASE` y el `utf8mb4`, que no aparecen en tus notas del curso. Ahora solo usa lo de las semanas 10 y 11 y lo de tus labs: `CREATE DATABASE IF NOT EXISTS`, `USE`, `CREATE TABLE IF NOT EXISTS`, claves primarias y foráneas, `AUTO_INCREMENT`, `DEFAULT` y `INSERT`. Recreé la base en XAMPP: 5 clientes, 6 equipos, 7 alquileres, coherente, y rechaza un alquiler con cliente inexistente.
- **Las validaciones** (días mayores o iguales a 1, tarifa mayor a 0, documento de 8 u 11 dígitos) ahora van en Java, que es donde las pide el curso.
- **`REPARTO-EQUIPAYA.md`:** quité la pista que usaba `ESCAPE`. Ahora pregunta si se puede revisar el texto del buscador en Java y rechazar `%` y `_` antes de armar el parámetro.

**Una duda que no puedo resolver yo:** la evaluación exige `JOIN`, `GROUP BY` y `LIKE` (reportes y buscador), pero tus notas de POO no los traen. ¿Los vieron en clase? Si no, dímelo y busco cómo resolverlo sin ellos.

**En la bóveda**
- Creé [Evaluación 3 - EquipaYa](Tecsup/Ciclo 2/POO Java/Tareas/Proyectos/Evaluación 3 - EquipaYa.md) con el enunciado, los 6 requerimientos, las reglas de cobro, el reparto, los datos de conexión, las decisiones, los pendientes y los 9 errores del modelo.
- Agregué el enlace en `Claude - Índice.md` y en `Ciclo 2 - Indice.md`. Verifiqué que los archivos existen, que las tildes se leen bien y que no traen BOM.
- No guardé contraseñas ni documentos de identidad.

**Pendiente de subir:** la versión corregida de `equipaya.sql` no está en `eva03`, que sigue con la del `CHECK`. El `REPARTO-EQUIPAYA.md` tampoco está subido.

---

## 15. JOIN, GROUP BY y LIKE sí se vieron

### Mensaje del usuario

> en el curso de base de datos, asi que si

### Qué hizo el asistente

- Actualizó la nota de la bóveda: reemplazó la "duda abierta" por la confirmación (2026-11-13) de que `JOIN`, `GROUP BY` y `LIKE` se vieron en Bases de Datos y se pueden usar en los reportes (req. 4) y el buscador (req. 3). El resto de SQL (`CHECK`, `DROP DATABASE`, etc.) sigue sin usarse hasta que se confirme.

### Respuesta del asistente (completa)

Entendido: `JOIN`, `GROUP BY` y `LIKE` sí se pueden usar, porque los vieron en Bases de Datos. Lo anoté en la nota de la bóveda, en [Evaluación 3 - EquipaYa](Tecsup/Ciclo 2/POO Java/Tareas/Proyectos/Evaluación 3 - EquipaYa.md).

Con eso, las consultas de los requerimientos 3 y 4 quedan permitidas: el buscador por parte del nombre (`LIKE`), la facturación por tipo (`GROUP BY`) y los pendientes con nombres (`JOIN`).

Otras funciones de SQL como `CHECK` o `DROP DATABASE` siguen sin usarse, porque no me dijiste que las vieron. Si en Bases de Datos también las vieron, dímelo y las vuelvo a considerar.

Sigue pendiente subir la versión corregida de `equipaya.sql` al repo; la que está en `eva03` todavía tiene el `CHECK`. ¿La subo?

---

## 16. Siguiente paso: `DatabaseConnector`

### Mensaje del usuario

> yayaa go go con lo que debo hacer

### Qué hizo el asistente

- Verificó que el código seguía igual (`DatabaseConnector.java` 37 bytes, `AlquilerModel.java` 720, `EquipoCamara.java` 454, `EquipoModel.java` 1189) y que `equipaya.sql` figuraba como modificado y `REPARTO-EQUIPAYA.md` como sin seguimiento en git.

### Respuesta del asistente (completa)

Tu código sigue igual, así que empiezas por el **`DatabaseConnector`** (30 a 45 min). Es la pieza que ya puede compilar y que Dan y Leo necesitan para conectarse.

**Qué escribir en `src/DatabaseConnector.java`**

Sigue el esquema de la semana 10 y de tu Lab 11. Necesita, en este orden:

1. **Tres atributos `private`** con la url, el usuario y la contraseña.
   - Url: `jdbc:mysql://localhost:3306/equipaya`
   - Usuario: `root`
   - Contraseña: texto vacío
2. **Un atributo `Connection`**, que empieza en `null`.
3. **Un método que abre la conexión** con `DriverManager.getConnection(...)`, envuelto en `try/catch (SQLException e)`.
   - Si falla, imprime `e.getMessage()` y deja la conexión en `null`.
4. **Un getter** que entrega la `Connection`.
5. **Un método que la cierra**, también con `try/catch`.

**Dos preguntas para decidir**

- ¿Cuándo se abre la conexión: una vez al arrancar el programa o en cada consulta? Con el requerimiento 5 (el sistema lento) en mente, ¿cuál conviene?
- ¿Qué devuelve el getter si la conexión falló? Ahí el controlador tiene que poder detectarlo.

Recuerda `import java.sql.*;` arriba (semana 10).

**Cómo probarlo**

1. En `Main.java`, crea el `DatabaseConnector`, abre la conexión y revisa si el getter devolvió algo distinto de `null`.
2. Imprime "Conectado" o el mensaje de error, y ciérrala.
3. Tienes que ver "Conectado" con XAMPP prendido, y el mensaje de error con MySQL apagado.

**Antes de ejecutar**

IntelliJ no te dejará correr nada hasta que `EquipoCamara.java` compile. Comenta temporalmente el cuerpo de `TarifaPorDia` o corrige la línea 11.

Cuando lo tengas, pásamelo y lo reviso contra las semanas 10 y 11.

La corrección de `equipaya.sql` sigue sin subir al repo. Si me dices que sí, la subo.

---

## 17. Este documento

### Mensaje del usuario

> crear un md de todo este chat sin quitar ningun detalle

Se creó este archivo, `CHAT-COMPLETO-EQUIPAYA.md`, en `C:\Users\HP\Downloads\Eva3\`. No se subió al repositorio.

---

## 18. Estado final del proyecto

**Repositorio:** https://github.com/DDREMARC/eva03 (rama `main`), carpeta local `C:\Users\HP\Downloads\Eva3`.

**Hecho**
- Driver MySQL en `lib/` y registrado en `Eva3.iml` (subido).
- `.gitignore` con `.idea/` (subido).
- Base `equipaya` creada en XAMPP con 3 tablas y datos de prueba (5 clientes, 6 equipos, 7 alquileres).
- `REPARTO-EQUIPAYA.md` escrito (sin subir).
- Nota del proyecto en la bóveda, con enlaces en los dos índices.

**Pendiente**
- Subir la versión corregida de `equipaya.sql` (la del repo todavía tiene `CHECK` y `DROP DATABASE`).
- Subir `REPARTO-EQUIPAYA.md` si se quiere que Dan y Leo lo vean.
- `DatabaseConnector` (Angel).
- `AlquilerModel` (hoy guarda datos de cliente) y `AlquilerController` (requerimientos 1 y 2).
- Corregir `EquipoModel` y `EquipoCamara` (los 9 puntos); `EquipoCamara.java:11` no compila.
- `EquipoAudio` y `EquipoIluminacion` no extienden `EquipoModel`; falta la interfaz.
- Llenar la tabla de nombres acordados (sección 5 del reparto): `equipaya`, `cliente`, `equipo`, `alquiler`, `documento`, `disponible`, `devuelto`, tipos `CAMARA`, `ILUMINACION`, `AUDIO`.
- Justificación escrita de a), b) y de cada requerimiento, una captura por requerimiento, y el código en un solo archivo de texto.
- La Parte 2 de la Evaluación 3 original (base `instituto`, JDBC) sigue sin hacer.

**Reglas de trabajo acordadas**
- Angel escribe todo el código; el asistente hace tareas (instalar, mover archivos, ejecutar, subir) y guía o revisa. Excepción puntual: el asistente escribió `equipaya.sql` a pedido de Angel.
- Solo lo visto en clase (semanas 1 a 11 de POO; `JOIN`, `GROUP BY` y `LIKE` confirmados de Bases de Datos). Nada de la semana 12: ni DAO ni transacciones.

---

## 19. Todos los commits y comandos relevantes

| Fecha | Acción | Resultado |
|---|---|---|
| 2026-11-12 | Clon de POO-FINAL, rama `eva3-angel`, push | commit `f6d41ee` (luego borrada) |
| 2026-11-12 | `git init -b main`, `git remote add origin https://github.com/DDREMARC/eva03.git`, `git push -u origin main` | commit `60b7fc1` |
| 2026-11-12 | `git push origin --delete eva3-angel` en POO-FINAL | rama borrada; queda `main` (`f59b0b8`) |
| 2026-11-13 | Subida de `lib/`, `Eva3.iml`, `.gitignore` | commit `7165e93` |
| 2026-11-13 | Subida de `equipaya.sql` (primera versión) | commit `95fb92d` |

Comandos útiles:

```bash
# Recrear la base desde cero (desde la carpeta del proyecto)
C:\xampp\mysql\bin\mysql.exe -u root -e "DROP DATABASE IF EXISTS equipaya;"
C:\xampp\mysql\bin\mysql.exe -u root < equipaya.sql

# Ver tablas
C:\xampp\mysql\bin\mysql.exe -u root equipaya -e "SELECT * FROM equipo;"

# Git
git pull
git add <archivos>
git commit -m "mensaje"
git push origin main
```

URL de conexión Java: `jdbc:mysql://localhost:3306/equipaya`, usuario `root`, sin contraseña.

---

## 20. Anexos

Los anexos siguientes contienen los textos completos tal como estaban al cierre del chat.

---

### Anexo A: texto completo de la Evaluación 3 (Parte Programación), extraído del .docx

`````text

Sistema de Gestión Académica
PARTE 1 – BASE DE DATOS
Crear una base de datos llamada:
instituto
Con las siguientes tablas:
Tabla: Curso
Crear una tabla llamada Curso con la siguiente estructura:
Campo
Tipo
id_curso
int PK autoincremental
nombre
varchar
docente
varchar
duracion_horas
int
estado
varchar (ACTIVO / INACTIVO)

Tabla: Estudiante
Crear una tabla llamada Estudiante con la siguiente estructura:
Campo
Tipo
id_estudiante
int PK autoincremental
nombres
varchar
apellidos
varchar
email
varchar
edad
int
promedio
float
estado
varchar (ACTIVO / INACTIVO)
Tabla: Matricula
Crear una tabla llamada Matricula con la siguiente estructura:
Campo
Tipo
id_matricula
int PK autoincremental
id_estudiante
int FK
id_curso
int FK
fecha_matricula
date
ciclo
varchar
Registrar como mínimo:
5 cursos
10 estudiantes
15 matrículas
Los datos deben contener:
estudiantes matriculados en varios cursos
cursos con múltiples estudiantes
estudiantes activos e inactivos
diferentes promedios
diferentes ciclos académicos
PARTE 2 – JAVA CON JDBC
1) Método para listar estudiantes
Implementar un método que:
Liste todos los estudiantes
Mostrar:
nombres
apellidos
email
promedio
estado
2) Método para registrar estudiante
Implementar un método que:
Inserte un nuevo estudiante
Los datos deben enviarse por parámetros
Validar si el registro fue insertado correctamente
3) Método para matricular estudiante
Implementar un método que:
Registre una matrícula
Recibir:
id_estudiante
id_curso
fecha_matricula
ciclo
Validar:
que el estudiante exista
que el curso exista
4) Método para actualizar estudiante
Implementar un método que permita modificar:
promedio
estado
La búsqueda debe hacerse por id_estudiante.
5) Método para eliminar matrícula
Implementar un método que:
Elimine una matrícula dada su id
Validar si el registro existe
6) Consulta por curso
Implementar un método que:
Liste todos los estudiantes matriculados en un curso específico
Mostrar:
nombre completo estudiante
curso
ciclo
promedio
7) Consulta por promedio
Implementar un método que:
Liste estudiantes cuyo promedio esté entre dos valores
RESTRICCIONES IMPORTANTES
Deberá utilizar PreparedStatement
Manejar excepciones con try-catch
Mostrar resultados en consola
Validar filas afectadas
Implementar en capas separadas:
Conexion
Modelo
Controlador
Vista
Usar Scanner para interacción con usuario

`````

---

### Anexo B: enunciado EquipaYa pegado por el usuario

`````text
EquipaYa alquila equipos audiovisuales a productoras pequeñas. Hasta hoy lo controla todo en una hoja de cálculo y eso le ha costado dinero. Varias veces un equipo figuraba como disponible cuando en realidad estaba alquilado. Además, después de un corte de luz quedó registrado un alquiler cuyo equipo nunca se marcó como ocupado. El dueño te pide una aplicación de consola en Java con MySQL.
Datos que maneja el negocio:

* Clientes: documento (DNI o RUC), nombre o razón social y teléfono.
* Equipos: código, descripción, tarifa diaria y si está disponible o no. Hay tres tipos y cada uno cobra distinto:
   * Cámaras: tarifa × días, más un seguro obligatorio del 15 %.
   * Iluminación: tarifa × días, con 10 % de descuento si el alquiler pasa de 5 días.
   * Audio: tarifa × días, cobrando siempre como mínimo 2 días.
* Alquileres: qué cliente alquiló qué equipo, fecha de inicio, número de días, monto cobrado y si el equipo ya fue devuelto.

Lo que dijo el dueño (textual):

1. “Que nunca más pase que el sistema diga que se alquiló y el equipo siga libre, ni al revés.”
2. “Si un equipo ya está fuera, nadie debería poder alquilarlo.”
3. “Quiero buscar clientes escribiendo solo una parte del nombre. El practicante anterior hizo un buscador, un amigo escribió algo raro y le aparecieron todos los clientes.”
4. “A fin de mes quiero ver cuánto facturé por cada tipo de equipo, siempre en el mismo orden. También quiero ver los alquileres pendientes de devolución con el nombre del cliente y la descripción del equipo, no con códigos.”
5. “En el mostrador se consulta al mismo cliente por su documento muchas veces al día y el sistema se pone lento.”
6. “Es posible que el próximo año pasemos a PostgreSQL y que agreguemos drones como nuevo tipo de equipo. No quiero que eso signifique rehacer el sistema.”

Se pide:
a) (4 pts) Escribe el script SQL de las tres tablas. Justifica las claves, las restricciones y la forma en que vas a guardar el tipo de equipo, de modo que al leerlo desde Java se pueda reconstruir el objeto correcto.
b) (4 pts) Diseña el modelo de clases y explica qué decidiste modelar como clase abstracta y qué como interfaz. Explica también por qué no elegiste la otra opción en cada caso.
c) (12 pts) Implementa la aplicación de forma que cumpla los seis requerimientos del dueño. Cada requerimiento se evalúa por separado, así que tu solución debe dejar claro cómo resuelve cada uno. Organízala en capas como prefieras, pero justifica la organización.

`````

---

### Anexo C: REPARTO-EQUIPAYA.md (versión final, con la pista de ESCAPE ya reemplazada)

`````markdown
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

`````

---

### Anexo D: equipaya.sql (versión corregida, solo lo visto en clase; es la que está en la base de XAMPP)

`````sql
-- ============================================================
-- EquipaYa: script de la base de datos (parte a)
-- Solo usa lo visto en clase: CREATE DATABASE, USE, CREATE TABLE,
-- PRIMARY KEY, FOREIGN KEY, AUTO_INCREMENT, DEFAULT, INSERT.
-- Las validaciones (dias >= 1, tarifa > 0, documento de 8 u 11
-- digitos) se hacen en Java antes de enviar los datos.
-- ============================================================

CREATE DATABASE IF NOT EXISTS equipaya;
USE equipaya;

-- ------------------------------------------------------------
-- CLIENTE
-- PK = documento (DNI de 8 digitos o RUC de 11). Es texto porque un
-- DNI puede empezar con cero. Al ser PK tiene indice: la consulta por
-- documento (req. 5) no recorre toda la tabla.
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS cliente (
    documento VARCHAR(11)  NOT NULL,
    nombre    VARCHAR(100) NOT NULL,
    telefono  VARCHAR(15),
    PRIMARY KEY (documento)
);

-- ------------------------------------------------------------
-- EQUIPO
-- PK = codigo (texto, el que usa el mostrador).
-- tipo = texto que identifica la clase Java a crear (CAMARA,
-- ILUMINACION, AUDIO). No hay lista fija de tipos en la tabla: agregar
-- DRON el proximo ano no obliga a modificarla (req. 6).
-- disponible = TRUE/FALSE (req. 2).
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS equipo (
    codigo        VARCHAR(10)   NOT NULL,
    descripcion   VARCHAR(100)  NOT NULL,
    tarifa_diaria DECIMAL(10,2) NOT NULL,
    disponible    BOOLEAN       NOT NULL DEFAULT TRUE,
    tipo          VARCHAR(20)   NOT NULL,
    PRIMARY KEY (codigo)
);

-- ------------------------------------------------------------
-- ALQUILER
-- PK = id_alquiler (autoincremental, no hay un dato natural unico:
-- el mismo cliente puede alquilar el mismo equipo muchas veces).
-- Las FK tienen el mismo tipo y tamano que las PK a las que apuntan.
-- monto = lo cobrado, calculado en Java con la regla de cada tipo.
-- devuelto = FALSE mientras el equipo siga fuera (req. 4).
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS alquiler (
    id_alquiler       INT           NOT NULL AUTO_INCREMENT,
    documento_cliente VARCHAR(11)   NOT NULL,
    codigo_equipo     VARCHAR(10)   NOT NULL,
    fecha_inicio      DATE          NOT NULL DEFAULT (CURRENT_DATE),
    dias              INT           NOT NULL,
    monto             DECIMAL(10,2) NOT NULL,
    devuelto          BOOLEAN       NOT NULL DEFAULT FALSE,
    PRIMARY KEY (id_alquiler),
    FOREIGN KEY (documento_cliente) REFERENCES cliente (documento),
    FOREIGN KEY (codigo_equipo)     REFERENCES equipo (codigo)
);

-- ------------------------------------------------------------
-- DATOS DE PRUEBA
-- ------------------------------------------------------------
INSERT INTO cliente (documento, nombre, telefono) VALUES
('04567890',    'Maria Quispe',             '987654321'),
('45678912',    'Carlos Rojas',             '976543210'),
('71234567',    'Ana Torres',               '965432109'),
('20512345678', 'Productora Luz Andina SAC', '014567890'),
('10765432198', 'Diana Salazar EIRL',       '954321098');

INSERT INTO equipo (codigo, descripcion, tarifa_diaria, disponible, tipo) VALUES
('CAM-001', 'Camara Sony FX3',          350.00, FALSE, 'CAMARA'),
('CAM-002', 'Camara Canon C70',         400.00, TRUE,  'CAMARA'),
('ILU-001', 'Panel LED Aputure 600d',   120.00, TRUE,  'ILUMINACION'),
('ILU-002', 'Kit de 3 softbox',          80.00, FALSE, 'ILUMINACION'),
('AUD-001', 'Microfono boom Rode NTG5',  40.00, TRUE,  'AUDIO'),
('AUD-002', 'Mezcladora Zoom F8',        90.00, TRUE,  'AUDIO');

-- Montos: camara = tarifa x dias x 1.15 | iluminacion = tarifa x dias
-- (x 0.90 si dias > 5) | audio = tarifa x max(dias, 2)
INSERT INTO alquiler (documento_cliente, codigo_equipo, fecha_inicio, dias, monto, devuelto) VALUES
('45678912',    'CAM-001', '2026-10-01', 2,  805.00, TRUE),
('45678912',    'CAM-002', '2026-10-10', 2,  920.00, TRUE),
('71234567',    'ILU-001', '2026-10-15', 7,  756.00, TRUE),
('04567890',    'AUD-001', '2026-10-20', 1,   80.00, TRUE),
('20512345678', 'AUD-002', '2026-10-25', 5,  450.00, TRUE),
('04567890',    'CAM-001', '2026-11-05', 3, 1207.50, FALSE),
('20512345678', 'ILU-002', '2026-11-08', 4,  320.00, FALSE);

`````

---

### Anexo E: nota de la bóveda Evaluación 3 - EquipaYa.md (versión final)

`````markdown
---
tipo: proyecto
estado: en curso
fecha: 2026-11-13
curso: Programación Orientada a Objetos (Java) - Tecsup, prof. Nilton Mercado Chavez
aliases: [Eva 3, Evaluación 3 programación, EquipaYa, eva03]
---

# Evaluación 3 - EquipaYa (alquiler de equipos audiovisuales)

Resumen: evaluación de programación en grupo (Angel, Dan y Leo). Aplicación de consola en Java con MySQL para un negocio que alquila cámaras, iluminación y audio. Solo se puede usar lo visto en las semanas 1 a 11: **nada de la semana 12** (DAO, interfaces DAO, transacciones).

## Datos para trabajar rápido

- Repositorio del grupo: https://github.com/DDREMARC/eva03 (rama `main`)
- Carpeta en la PC de Angel: `C:\Users\HP\Downloads\Eva3`
- Base de datos: `equipaya` en XAMPP (en realidad es MariaDB 10.4), usuario `root`, sin contraseña
- URL JDBC: `jdbc:mysql://localhost:3306/equipaya`
- Driver: `lib/mysql-connector-j-9.3.0.jar` (ya está en el repo y registrado en `Eva3.iml`)
- Script SQL: `equipaya.sql` (3 tablas con datos de prueba). Para recrear la base: `C:\xampp\mysql\bin\mysql.exe -u root -e "DROP DATABASE IF EXISTS equipaya;"` y luego `mysql.exe -u root < equipaya.sql`
- Reparto del trabajo: archivo `REPARTO-EQUIPAYA.md` (en la carpeta del proyecto, todavía sin subir al repo)
- Si sale "Communications link failure": MySQL está apagado en XAMPP.

## Qué se pide (enunciado)

- **a) 4 pts:** script SQL de las 3 tablas, justificando claves, restricciones y cómo se guarda el tipo de equipo para reconstruir el objeto correcto desde Java.
- **b) 4 pts:** modelo de clases: qué es clase abstracta, qué es interfaz y por qué no se eligió la otra opción en cada caso.
- **c) 12 pts:** aplicación en capas que cumpla los 6 requerimientos del dueño; cada uno se evalúa por separado y debe quedar claro cómo se resuelve. Justificar la organización.

### Los 6 requerimientos

1. Que nunca más el sistema diga "alquilado" y el equipo siga libre, ni al revés (hubo un corte de luz).
2. Un equipo que ya está fuera no se puede volver a alquilar.
3. Buscar clientes por parte del nombre, sin que un texto raro devuelva a todos.
4. A fin de mes: lo facturado por tipo de equipo (siempre en el mismo orden) y los alquileres pendientes con nombre del cliente y descripción del equipo (no códigos).
5. Consultar muchas veces al mismo cliente por documento sin que el sistema se ponga lento.
6. Poder pasar a PostgreSQL y agregar drones sin rehacer el sistema.

### Reglas de cobro

- Cámaras: tarifa × días, más seguro obligatorio del 15 %.
- Iluminación: tarifa × días, 10 % de descuento si pasa de 5 días (`> 5`).
- Audio: tarifa × días, cobrando como mínimo 2 días.

## Estructura (MVC de la semana 11)

`Modelo` (ficha por tabla + jerarquía de equipos), `Controlador` (reglas del negocio), `DatabaseConnector` (una sola clase, la única que ejecuta SQL), `MainView` (menú, el `Scanner` vive aquí) y `Main` (solo arranca la vista). Con `PreparedStatement` para todo valor del usuario.

## Reparto

- **Angel:** script SQL, `DatabaseConnector`, `AlquilerModel` y `AlquilerController` (requerimientos 1 y 2).
- **Leo:** modelo de clases (abstracta + interfaz), `EquipoController`, facturación por tipo (4a), extensibilidad (6), `MainView` y `Main`.
- **Dan:** clientes, buscador (3), pendientes con nombres (4b) y consulta por documento (5).

## Decisiones tomadas en el script

- `cliente`: PK `documento` (texto, por si el DNI empieza con cero y por el RUC de 11 dígitos); al ser PK tiene índice (req. 5).
- `equipo`: PK `codigo`; `tipo` es texto sin lista fija en la tabla, así el dron no obliga a cambiarla (req. 6); `disponible` es booleano.
- `alquiler`: PK `id_alquiler` autoincremental; claves foráneas del mismo tipo y tamaño que las claves a las que apuntan; `monto` con `DECIMAL(10,2)`.
- Las validaciones (días ≥ 1, tarifa > 0, documento de 8 u 11 dígitos) van en Java, porque `CHECK` no se vio en clase.
- Sin transacciones (semana 12). Idea para el req. 1: actualizar primero el equipo con `UPDATE ... WHERE disponible = TRUE` y revisar las filas afectadas; si el alquiler falla después, revertir; al arrancar, revisar equipos ocupados sin alquiler abierto y al revés.

## Pendientes

- [x] Driver MySQL en `lib/` y registrado en el proyecto
- [x] Script `equipaya.sql` creado, ejecutado en XAMPP y subido al repo (la versión con `CHECK` y `DROP DATABASE` se corrigió después a solo lo visto en clase; falta subir la corrección)
- [x] Reparto en `REPARTO-EQUIPAYA.md`
- [ ] `DatabaseConnector` (Angel)
- [ ] `AlquilerModel`: hoy guarda datos de cliente; debe guardar cliente, equipo, fecha, días, monto y devuelto
- [ ] `AlquilerController`: requerimientos 1 y 2
- [ ] Corregir `EquipoModel` y `EquipoCamara` (ver errores abajo)
- [ ] `EquipoAudio` y `EquipoIluminacion` aún no extienden `EquipoModel`; falta la interfaz
- [ ] Llenar la tabla de nombres acordados (sección 5 del reparto) y avisar a Dan y Leo
- [ ] Justificación escrita de a), b) y cada requerimiento, con una captura por requerimiento
- [ ] Juntar el código en un solo archivo de texto

## Errores que ya aparecieron en el avance (no repetir)

1. `EquipoCamara.java:11` no compila: variable `tarifaPorDia` declarada dos veces y el método es `void`.
2. El seguro es 15 % del subtotal, no `+ 0.15`; no guardarlo como atributo por objeto (una regla común puede ser `static final`).
3. `dias` no es atributo del equipo, es dato de cada alquiler.
4. Método abstracto con nombre en mayúscula, sin retorno y con parámetro que ya es atributo; debe devolver el monto.
5. Montos con `float`: usar `double`.
6. Acceso mezclado (`estado` privado, el resto `protected`); usar `private` con getters.
7. `AlquilerModel` tiene datos de cliente; `ClientesModel` está vacío.
8. `dni` como `int` no sirve para un RUC ni para un DNI con cero inicial: usar texto.
9. Sin `setCodigo` si el código identifica al equipo.

## Decisiones de trabajo

- **Angel escribe todo el código.** Claude solo hace tareas (instalar, mover archivos, subir al repo, ejecutar scripts) y guía o revisa. Excepción hecha por Angel el 2026-11-13: Claude escribió el script `equipaya.sql`.
- **Solo lo visto en clase** (skill `poo-java-checklist`, semanas 1 a 11). En SQL no usar `CHECK`, `DROP DATABASE` ni funciones propias de MySQL no vistas; para comodines de `LIKE` validar el texto en Java.
- `JOIN`, `GROUP BY` y `LIKE` sí se pueden usar: Angel confirmó (2026-11-13) que se vieron en el curso de Bases de Datos. Se usan en los reportes (req. 4) y el buscador (req. 3). Lo demás de SQL (`CHECK`, `DROP DATABASE`, etc.) sigue sin usarse mientras no se confirme.

## Comandos útiles

- Subir cambios: `git add <archivos>`, `git commit -m "mensaje"`, `git push origin main`. Antes de empezar: `git pull`.
- Ver tablas desde consola: `C:\xampp\mysql\bin\mysql.exe -u root equipaya -e "SELECT * FROM equipo;"`

## Enlaces

- [[00-poo-java-moc]] · [[semana-11-preparedstatement-mvc]] · [[semana-09-abstract-e-interface]] · [[notas-y-comentarios-del-profesor]] · [[poo-java-checklist]]

---
Parte de [[Claude - Neurona central]]

`````

---

### Anexo F: skill poo-java-checklist (SKILL.md)

`````markdown
---
name: "poo-java-checklist"
description: "Usar al escribir, revisar o corregir tareas de Programación Orientada a Objetos en Java (POO) de Angel Gabriel: valida que el código cumpla la rúbrica, no repita errores pasados, y no use conceptos que aún no se han visto en clase según el registro semanal de teoría."
---

# Revisión de tareas de POO (Java) — progresiva por semana

Esta skill tiene dos partes: (A) un checklist de errores reales que el profesor ya marcó en tareas anteriores de Angel Gabriel (Semanas 1 a 11, curso de Diseño y Desarrollo de Software, Tecsup), y (B) un protocolo para que el código de cada semana use **solo** lo que ya se enseñó en clase hasta esa semana, ni una construcción más.

## A. Registro semanal (memoria persistente)

Angel va a compartir, semana por semana: la teoría/temas nuevos vistos en clase, el código que él escribe, el comentario del profesor sobre la entrega, y la rúbrica a cumplir.

Mantener todo esto en el archivo de memoria `/areas/poo-java-curriculum.md`. Cuando Angel comparta teoría, un comentario o una rúbrica nueva:

1. Leer el archivo actual (`memory_read`) si existe; si no existe, crearlo (`memory_write` con `if_version: "new"`).
2. Agregar una sección `## Semana N` (si no existe aún) con sub-apartados:
   - `Temas nuevos vistos`: lista breve de los conceptos/estructuras que la teoría de esa semana introduce (ej. "herencia", "interfaces", "HashSet y equals/hashCode", "JDBC", "PreparedStatement", "MVC").
   - `Rúbrica`: los requisitos/restricciones explícitas que debe cumplir la tarea de esa semana (ej. "no usar abstract", "un archivo por ejercicio").
   - `Comentario del profesor`: el feedback recibido sobre la entrega de esa semana, si lo hay. Transcribir tanto lo positivo como lo negativo tal como lo dio el profesor, no solo un resumen genérico — el detalle concreto (qué método quedó sin usar, qué validación faltó, qué sí funcionó bien) es lo que después se convierte en checklist reutilizable.
3. Usar `memory_append` o `memory_str_replace` para no reescribir todo el archivo cada vez; usar `memory_write` solo si hay que reestructurar.
4. Si Angel comparte el PPT real de una semana que ya estaba registrada con una nota de "no confirmado" o "de otro ciclo", reemplazar esa sección por el contenido real confirmado en vez de solo agregarlo al lado — el registro debe reflejar siempre la mejor información disponible, no acumular versiones contradictorias.
5. Esto es información de curso pedida explícitamente por Angel para llevar seguimiento — registrar tal cual la comparta, sin inventar temas que él no haya mencionado.

## B. Regla de oro: solo lo visto hasta esa semana

Antes de escribir o revisar código para la semana N:

1. Leer `/areas/poo-java-curriculum.md` y construir la lista acumulada de "temas vistos" desde la Semana 1 hasta la Semana N (inclusive).
2. El código de la Semana N **no puede usar ninguna construcción, clase o mecanismo de Java que no aparezca en esa lista acumulada**, aunque sea válida y más simple o elegante. Ejemplos: si todavía no se ha visto `ArrayList`, no usarlo aunque resuelva el problema más fácil; si todavía no se vieron interfaces, no usarlas aunque el diseño "ideal" las pida; si todavía no se vio JDBC, no persistir datos en una base de datos aunque parezca la solución más realista; si todavía no se vio `PreparedStatement` (antes de Semana 11), no usarlo aunque sea más seguro que `Statement`.
3. Si el problema parece requerir algo no visto aún, resolverlo con lo disponible hasta esa semana (arreglos, ciclos, condicionales, clases básicas, etc.) en vez de adelantarse al temario.
4. Si de verdad no hay forma de resolverlo sin un concepto no visto, decirlo explícitamente a Angel antes de usarlo ("esto normalmente se resolvería con X, pero como aún no se ha visto en clase, lo hago con Y").
5. Si no hay registro todavía para una semana (Angel no envió la teoría de esa semana), preguntar qué se vio en clase antes de asumir qué está permitido, en vez de adivinar.
6. Ojo con contradicciones entre la teoría general de una semana y la rúbrica específica de un proyecto evaluado: por ejemplo, la Semana 9 enseña `abstract` a fondo y el Laboratorio 9 lo exige, pero otros proyectos evaluados (semanas 5 y 7) prohíben expresamente `abstract`; o la Semana 10 exige explícitamente usar `Statement` (no `PreparedStatement`, aún no visto en ese momento) aunque la teoría de Semana 11 después enseñe algo mejor. Siempre revisar la rúbrica del proyecto concreto antes de asumir qué está permitido, aunque la teoría de esa semana (o de una semana posterior) ya lo haya cubierto.

## C. Checklist de errores que ya se repitieron (revisar siempre antes de entregar)

1. **Estructuras permitidas**: si el enunciado prohíbe `ArrayList`, `HashSet`, `TreeSet`, `sort()` o `for-each`, usar arreglos de objetos con contador manual y `for` tradicional. Si se pide ordenar manualmente, usar burbuja u otro algoritmo manual, nunca `Collections.sort()`/`Arrays.sort()`. Si se permite `HashSet`/`TreeSet`, implementar `equals()`/`hashCode()` con el identificador real (placa, DNI, correo) y agregar criterio secundario en los `Comparator` para no perder registros con valores repetidos.
2. **Un archivo por ejercicio**, si así se pide.
3. **Encapsulamiento**: atributos siempre `private`, acceso por getters/setters. No agregar setter a un atributo usado en `equals()`/`hashCode()` (ej. placa) si el objeto puede estar en un `HashSet`/`TreeSet`.
4. **Nombres exactos** de clases e interfaces según el enunciado; evitar nombres que choquen con clases de Java (ej. `Package`).
5. **Menús completos**: opción de salida dedicada y correcta (nunca cae por `default`), operaciones separadas cuando el enunciado pide dos cosas distintas (ej. "mostrar todos" vs "mostrar info completa por polimorfismo"), mensajes claros cuando una búsqueda/eliminación no encuentra nada, control de colecciones vacías, y evitar duplicar identificadores únicos al registrar.
6. **Estado del objeto vs. dato de una operación puntual**: no guardar como atributo permanente algo que pertenece a una operación específica (ej. días de un alquiler no es atributo del vehículo).
7. **Cerrar el `Scanner`** siempre al finalizar el programa.
8. **Restricciones explícitas** (ej. prohibición de `abstract`): tratarlas como checklist literal, no como sugerencia.
9. **Clases abstractas e interfaces** (desde Semana 9): no instanciar una clase abstracta ni una interfaz directamente (`new ClaseAbstracta()` o `new Interfaz()` no compilan); toda clase concreta que herede de una abstracta debe implementar TODOS sus métodos abstractos, o también debe declararse `abstract`; un método abstracto nunca puede ser `private`, `static` ni `final`; `super(...)` debe ser la primera instrucción del constructor de la clase hija; no llamar desde una referencia de un tipo (ej. la clase abstracta base) un método que solo existe en una interfaz o subclase más específica — si se necesita ese método, declarar la variable con el tipo correcto (la interfaz o la subclase).
10. **Usar de verdad los métodos abstractos que existen para habilitar polimorfismo** (error real marcado por el profesor en el Lab 9): si una clase abstracta declara un método abstracto tipo `esIngreso()`/`esX()` precisamente para que el código recorra UNA sola lista del tipo base y decida con ese método, no mantener listas separadas por subtipo y sumarlas por separado — eso deja el método abstracto como código muerto. Si existe un método abstracto pensado para distinguir comportamiento entre subclases, usarlo en el punto donde se procesa la colección, no evitarlo con listas o ifs paralelos.
11. **CRUD completo para TODAS las entidades que lo requieran**, no solo para algunas. Si el enunciado pide gestionar varias entidades (ej. clientes, empleados, ventas, gastos), cada una necesita las operaciones que le correspondan (alta/baja/modificación/consulta) — no es aceptable implementar CRUD completo solo para las entidades "más fáciles" y dejar las demás sin modificar/eliminar.
12. **Validar entradas numéricas del `Scanner`**: `scanner.nextInt()` y `scanner.nextDouble()` lanzan excepción si el usuario escribe una letra en vez de un número, y eso cierra el programa. Validar con `hasNextInt()`/`hasNextDouble()` antes de leer, o envolver la lectura en un `try/catch` que permita reintentar, en cualquier menú o campo numérico.
13. **Usar `double` (no `int`) para montos de dinero**, para no perder céntimos al redondear. En reportes que mezclan ingresos cobrados y pendientes, separar explícitamente "cobrado" de "pendiente" en vez de sumar el valor total de una venta como si ya estuviera cobrado.
14. **Avisar antes de eliminar una entidad con relaciones pendientes** (ej. un cliente con ventas o deuda asociada) en vez de dejar referencias huérfanas en silencio.
15. **JDBC con Statement (Semana 10)**: si el proyecto persiste datos en una base de datos y la rúbrica exige `Statement` (no `PreparedStatement` aún), envolver siempre la conexión y las operaciones SQL en `try/catch (SQLException e)`; cerrar siempre `ResultSet`, `Statement` y `Connection` al terminar (en ese orden); revisar la URL de conexión (`jdbc:gestor://servidor:puerto/base_de_datos`), el driver agregado al proyecto, y que la consulta SQL esté bien escrita antes de asumir que el error es de otro tipo; usar `executeQuery()` solo para `SELECT` y `executeUpdate()` para `INSERT`/`UPDATE`/`DELETE`; si se arma el `String sql` concatenando datos ingresados por el usuario, validar bien esos datos antes de construir la consulta (no hay forma de evitar la concatenación con `Statement` puro).
16. **PreparedStatement (desde Semana 11) — preferir sobre Statement cuando ya esté visto y la rúbrica lo permita**: nunca concatenar valores del usuario dentro del `String sql`; usar siempre `?` como marcador de posición y asignar con los métodos `set` correctos (`setInt`, `setString`, `setDouble`, etc.) según el tipo de dato; recordar que los parámetros se numeran desde **1**, no desde 0; el orden de los `set` debe coincidir exactamente con el orden de los `?` en el SQL (en UPDATE, los primeros `?` suelen ser los nuevos valores y el último suele ser la condición del WHERE); nunca poner comillas manualmente alrededor de un `?`; usar `executeQuery()` solo para SELECT y `executeUpdate()` para INSERT/UPDATE/DELETE (igual que con Statement); cerrar `ResultSet`, `PreparedStatement` y `Connection` al terminar, ya que `PreparedStatement` hereda de `Statement` y también debe cerrarse; antes de ejecutar, verificar que la cantidad de `?` coincida con la cantidad de `set` hechos y que todos los parámetros tengan valor asignado.
17. **MVC (desde Semana 11)**: si el proyecto pide o se beneficia de estructura MVC, mantener separadas las responsabilidades — el Modelo (ej. `ProductModel`) solo representa datos de una entidad (atributos privados, constructor, getters/setters, máximo un método simple para mostrar su propia info); el Controlador (ej. `ProductController`) administra la colección de objetos del modelo (agregar, listar, limpiar) y recibe datos ya procesados, no accede directamente a la base de datos; la clase de conexión/servicio (ej. `DatabaseConnector`) es la única que ejecuta SQL y entrega los resultados al controlador; la Vista (ej. `MainView`) es la única que muestra el menú, lee la opción del usuario y muestra mensajes; `Main` solo crea la vista principal y arranca el programa. No mezclar: evitar que el controlador imprima directamente en consola con formato de vista, o que la vista ejecute SQL directamente.

## D. Flujo al llamar esta skill

1. Preguntar o confirmar de qué semana es la tarea.
2. Leer `/areas/poo-java-curriculum.md` y sacar la lista acumulada de temas vistos hasta esa semana, más la rúbrica específica de esa semana.
3. Si Angel pide escribir código nuevo: programarlo respetando (B) y la rúbrica de esa semana desde el inicio.
4. Si Angel pide revisar código ya escrito: comparar línea por línea contra (B), la rúbrica de esa semana y el checklist (C) — para proyectos que usan base de datos, incluir también el punto 15 (JDBC/Statement) o el 16 (PreparedStatement) según qué permita la rúbrica de esa semana, y el 17 (MVC) si el proyecto usa esa estructura; listar explícitamente qué cumple y qué no, igual que lo haría el profesor al calificar.
5. Si Angel comparte teoría, comentario o rúbrica nueva en el mensaje, actualizar primero el registro (A) antes de responder.
`````
