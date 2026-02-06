DB_PATH = "instituto.db"

# ==================== TABLAS ====================

CREATE_TABLE_ADMINS = """
    CREATE TABLE IF NOT EXISTS admins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
    );
"""

CREATE_TABLE_ALUMNOS = """
    CREATE TABLE IF NOT EXISTS alumnos (
        id_alumno INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        dni TEXT NOT NULL UNIQUE,
        fecha_nacimiento TEXT,
        telefono TEXT,
        email TEXT,
        direccion TEXT,
        activo INTEGER DEFAULT 1
    );
"""

CREATE_TABLE_PROFESORES = """
    CREATE TABLE IF NOT EXISTS profesores (
        id_profesor INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        apellidos TEXT NOT NULL,
        dni TEXT NOT NULL UNIQUE,
        telefono TEXT,
        email TEXT,
        especialidad TEXT,
        activo INTEGER DEFAULT 1
    );
"""

CREATE_TABLE_DIRECCION = """
    CREATE TABLE IF NOT EXISTS direccion (
        id_direccion INTEGER PRIMARY KEY AUTOINCREMENT,
        id_profesor INTEGER NOT NULL,
        cargo TEXT NOT NULL CHECK(cargo IN ('Director', 'Jefe de Estudios', 'Secretario')),
        fecha_inicio TEXT NOT NULL,
        fecha_fin TEXT,
        activo INTEGER DEFAULT 1,
        FOREIGN KEY (id_profesor) REFERENCES profesores(id_profesor)
    );
"""

CREATE_TABLE_AULAS = """
    CREATE TABLE IF NOT EXISTS aulas (
        id_aula INTEGER PRIMARY KEY AUTOINCREMENT,
        numero TEXT NOT NULL UNIQUE,
        capacidad INTEGER NOT NULL,
        tipo TEXT DEFAULT 'Estándar',
        equipamiento TEXT,
        activo INTEGER DEFAULT 1
    );
"""

CREATE_TABLE_MATERIALES = """
    CREATE TABLE IF NOT EXISTS materiales (
        id_material INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER DEFAULT 0,
        id_aula INTEGER,
        estado TEXT DEFAULT 'Bueno' CHECK(estado IN ('Bueno', 'Regular', 'Malo', 'En reparación')),
        FOREIGN KEY (id_aula) REFERENCES aulas(id_aula)
    );
"""

CREATE_TABLE_ASIGNATURAS = """
    CREATE TABLE IF NOT EXISTS asignaturas (
        id_asignatura INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        departamento TEXT NOT NULL,
        curso TEXT,
        horas_semanales INTEGER DEFAULT 0,
        activo INTEGER DEFAULT 1
    );
"""

CREATE_TABLE_CLASES = """
    CREATE TABLE IF NOT EXISTS clases (
        id_clase INTEGER PRIMARY KEY AUTOINCREMENT,
        id_profesor INTEGER NOT NULL,
        id_aula INTEGER NOT NULL,
        id_asignatura INTEGER NOT NULL,
        anio_academico TEXT NOT NULL,
        horario TEXT,
        FOREIGN KEY (id_profesor) REFERENCES profesores(id_profesor),
        FOREIGN KEY (id_aula) REFERENCES aulas(id_aula),
        FOREIGN KEY (id_asignatura) REFERENCES asignaturas(id_asignatura)
    );
"""

CREATE_TABLE_MATRICULAS = """
    CREATE TABLE IF NOT EXISTS matriculas (
        id_matricula INTEGER PRIMARY KEY AUTOINCREMENT,
        id_alumno INTEGER NOT NULL,
        anio_academico TEXT NOT NULL,
        fecha_matricula TEXT NOT NULL,
        activo INTEGER DEFAULT 1,
        FOREIGN KEY (id_alumno) REFERENCES alumnos(id_alumno),
        UNIQUE(id_alumno, anio_academico)
    );
"""

CREATE_TABLE_CONVOCATORIAS = """
    CREATE TABLE IF NOT EXISTS convocatorias (
        id_convocatoria INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        anio_academico TEXT NOT NULL,
        fecha_inicio TEXT,
        fecha_fin TEXT
    );
"""

CREATE_TABLE_CALIFICACIONES = """
    CREATE TABLE IF NOT EXISTS calificaciones (
        id_calificacion INTEGER PRIMARY KEY AUTOINCREMENT,
        id_matricula INTEGER NOT NULL,
        id_clase INTEGER NOT NULL,
        id_convocatoria INTEGER NOT NULL,
        nota REAL CHECK(nota >= 0 AND nota <= 10),
        observaciones TEXT,
        FOREIGN KEY (id_matricula) REFERENCES matriculas(id_matricula),
        FOREIGN KEY (id_clase) REFERENCES clases(id_clase),
        FOREIGN KEY (id_convocatoria) REFERENCES convocatorias(id_convocatoria),
        UNIQUE(id_matricula, id_clase, id_convocatoria)
    );
"""

# ==================== QUERIES ADMINS ====================

SELECT_ADMIN = "SELECT id FROM admins WHERE username = ? AND password = ?"
INSERT_ADMIN = "INSERT INTO admins (username, password) VALUES (?, ?)"

# ==================== QUERIES ALUMNOS ====================

INSERT_ALUMNO = """
    INSERT INTO alumnos (nombre, apellidos, dni, fecha_nacimiento, telefono, email, direccion, activo)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
"""

SELECT_ALL_ALUMNOS = "SELECT * FROM alumnos WHERE activo = 1 ORDER BY apellidos, nombre"

SELECT_ALUMNO_BY_ID = "SELECT * FROM alumnos WHERE id_alumno = ?"

SELECT_ALUMNO_BY_DNI = "SELECT * FROM alumnos WHERE dni = ?"

UPDATE_ALUMNO = """
    UPDATE alumnos 
    SET nombre = ?, apellidos = ?, dni = ?, fecha_nacimiento = ?, 
        telefono = ?, email = ?, direccion = ?, activo = ?
    WHERE id_alumno = ?
"""

DELETE_ALUMNO = "UPDATE alumnos SET activo = 0 WHERE id_alumno = ?"

# ==================== QUERIES PROFESORES ====================

INSERT_PROFESOR = """
    INSERT INTO profesores (nombre, apellidos, dni, telefono, email, especialidad, activo)
    VALUES (?, ?, ?, ?, ?, ?, ?)
"""

SELECT_ALL_PROFESORES = "SELECT * FROM profesores WHERE activo = 1 ORDER BY apellidos, nombre"

SELECT_PROFESOR_BY_ID = "SELECT * FROM profesores WHERE id_profesor = ?"

SELECT_PROFESOR_BY_DNI = "SELECT * FROM profesores WHERE dni = ?"

UPDATE_PROFESOR = """
    UPDATE profesores 
    SET nombre = ?, apellidos = ?, dni = ?, telefono = ?, email = ?, especialidad = ?, activo = ?
    WHERE id_profesor = ?
"""

DELETE_PROFESOR = "UPDATE profesores SET activo = 0 WHERE id_profesor = ?"

# ==================== QUERIES DIRECCION ====================

INSERT_DIRECCION = """
    INSERT INTO direccion (id_profesor, cargo, fecha_inicio, fecha_fin, activo)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_ALL_DIRECCION = """
    SELECT d.*, p.nombre, p.apellidos 
    FROM direccion d
    JOIN profesores p ON d.id_profesor = p.id_profesor
    WHERE d.activo = 1
    ORDER BY d.cargo
"""

SELECT_DIRECCION_BY_ID = "SELECT * FROM direccion WHERE id_direccion = ?"

UPDATE_DIRECCION = """
    UPDATE direccion 
    SET id_profesor = ?, cargo = ?, fecha_inicio = ?, fecha_fin = ?, activo = ?
    WHERE id_direccion = ?
"""

DELETE_DIRECCION = "UPDATE direccion SET activo = 0 WHERE id_direccion = ?"

# ==================== QUERIES AULAS ====================

INSERT_AULA = """
    INSERT INTO aulas (numero, capacidad, tipo, equipamiento, activo)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_ALL_AULAS = "SELECT * FROM aulas WHERE activo = 1 ORDER BY numero"

SELECT_AULA_BY_ID = "SELECT * FROM aulas WHERE id_aula = ?"

UPDATE_AULA = """
    UPDATE aulas 
    SET numero = ?, capacidad = ?, tipo = ?, equipamiento = ?, activo = ?
    WHERE id_aula = ?
"""

DELETE_AULA = "UPDATE aulas SET activo = 0 WHERE id_aula = ?"

# ==================== QUERIES MATERIALES ====================

INSERT_MATERIAL = """
    INSERT INTO materiales (nombre, descripcion, cantidad, id_aula, estado)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_ALL_MATERIALES = """
    SELECT m.*, a.numero as aula_numero
    FROM materiales m
    LEFT JOIN aulas a ON m.id_aula = a.id_aula
    ORDER BY m.nombre
"""

SELECT_MATERIAL_BY_ID = "SELECT * FROM materiales WHERE id_material = ?"

SELECT_MATERIALES_BY_AULA = """
    SELECT * FROM materiales WHERE id_aula = ? ORDER BY nombre
"""

UPDATE_MATERIAL = """
    UPDATE materiales 
    SET nombre = ?, descripcion = ?, cantidad = ?, id_aula = ?, estado = ?
    WHERE id_material = ?
"""

DELETE_MATERIAL = "DELETE FROM materiales WHERE id_material = ?"

# ==================== QUERIES ASIGNATURAS ====================

INSERT_ASIGNATURA = """
    INSERT INTO asignaturas (nombre, departamento, curso, horas_semanales, activo)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_ALL_ASIGNATURAS = "SELECT * FROM asignaturas WHERE activo = 1 ORDER BY nombre"

SELECT_ASIGNATURA_BY_ID = "SELECT * FROM asignaturas WHERE id_asignatura = ?"

UPDATE_ASIGNATURA = """
    UPDATE asignaturas 
    SET nombre = ?, departamento = ?, curso = ?, horas_semanales = ?, activo = ?
    WHERE id_asignatura = ?
"""

DELETE_ASIGNATURA = "UPDATE asignaturas SET activo = 0 WHERE id_asignatura = ?"

# ==================== QUERIES CLASES ====================

INSERT_CLASE = """
    INSERT INTO clases (id_profesor, id_aula, id_asignatura, anio_academico, horario)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_ALL_CLASES = """
    SELECT c.*, p.nombre as profesor_nombre, p.apellidos as profesor_apellidos,
           a.numero as aula_numero, asig.nombre as asignatura_nombre
    FROM clases c
    JOIN profesores p ON c.id_profesor = p.id_profesor
    JOIN aulas a ON c.id_aula = a.id_aula
    JOIN asignaturas asig ON c.id_asignatura = asig.id_asignatura
    ORDER BY c.anio_academico DESC, asig.nombre
"""

SELECT_CLASE_BY_ID = "SELECT * FROM clases WHERE id_clase = ?"

SELECT_CLASES_BY_ANIO = """
    SELECT c.*, p.nombre as profesor_nombre, p.apellidos as profesor_apellidos,
           a.numero as aula_numero, asig.nombre as asignatura_nombre
    FROM clases c
    JOIN profesores p ON c.id_profesor = p.id_profesor
    JOIN aulas a ON c.id_aula = a.id_aula
    JOIN asignaturas asig ON c.id_asignatura = asig.id_asignatura
    WHERE c.anio_academico = ?
    ORDER BY asig.nombre
"""

UPDATE_CLASE = """
    UPDATE clases 
    SET id_profesor = ?, id_aula = ?, id_asignatura = ?, anio_academico = ?, horario = ?
    WHERE id_clase = ?
"""

DELETE_CLASE = "DELETE FROM clases WHERE id_clase = ?"

# ==================== QUERIES MATRICULAS ====================

INSERT_MATRICULA = """
    INSERT INTO matriculas (id_alumno, anio_academico, fecha_matricula, activo)
    VALUES (?, ?, ?, ?)
"""

SELECT_ALL_MATRICULAS = """
    SELECT m.*, a.nombre, a.apellidos, a.dni
    FROM matriculas m
    JOIN alumnos a ON m.id_alumno = a.id_alumno
    WHERE m.activo = 1
    ORDER BY m.anio_academico DESC, a.apellidos, a.nombre
"""

SELECT_MATRICULA_BY_ID = "SELECT * FROM matriculas WHERE id_matricula = ?"

SELECT_MATRICULAS_BY_ALUMNO = """
    SELECT * FROM matriculas WHERE id_alumno = ? AND activo = 1 ORDER BY anio_academico DESC
"""

SELECT_MATRICULAS_BY_ANIO = """
    SELECT m.*, a.nombre, a.apellidos, a.dni
    FROM matriculas m
    JOIN alumnos a ON m.id_alumno = a.id_alumno
    WHERE m.anio_academico = ? AND m.activo = 1
    ORDER BY a.apellidos, a.nombre
"""

UPDATE_MATRICULA = """
    UPDATE matriculas 
    SET id_alumno = ?, anio_academico = ?, fecha_matricula = ?, activo = ?
    WHERE id_matricula = ?
"""

DELETE_MATRICULA = "UPDATE matriculas SET activo = 0 WHERE id_matricula = ?"

# ==================== QUERIES CONVOCATORIAS ====================

INSERT_CONVOCATORIA = """
    INSERT INTO convocatorias (nombre, anio_academico, fecha_inicio, fecha_fin)
    VALUES (?, ?, ?, ?)
"""

SELECT_ALL_CONVOCATORIAS = "SELECT * FROM convocatorias ORDER BY anio_academico DESC, nombre"

SELECT_CONVOCATORIA_BY_ID = "SELECT * FROM convocatorias WHERE id_convocatoria = ?"

SELECT_CONVOCATORIAS_BY_ANIO = """
    SELECT * FROM convocatorias WHERE anio_academico = ? ORDER BY fecha_inicio
"""

UPDATE_CONVOCATORIA = """
    UPDATE convocatorias 
    SET nombre = ?, anio_academico = ?, fecha_inicio = ?, fecha_fin = ?
    WHERE id_convocatoria = ?
"""

DELETE_CONVOCATORIA = "DELETE FROM convocatorias WHERE id_convocatoria = ?"

# ==================== QUERIES CALIFICACIONES ====================

INSERT_CALIFICACION = """
    INSERT INTO calificaciones (id_matricula, id_clase, id_convocatoria, nota, observaciones)
    VALUES (?, ?, ?, ?, ?)
"""

SELECT_CALIFICACIONES_BY_MATRICULA = """
    SELECT cal.*, c.nombre as convocatoria_nombre, 
           asig.nombre as asignatura_nombre, cl.anio_academico
    FROM calificaciones cal
    JOIN convocatorias c ON cal.id_convocatoria = c.id_convocatoria
    JOIN clases cl ON cal.id_clase = cl.id_clase
    JOIN asignaturas asig ON cl.id_asignatura = asig.id_asignatura
    WHERE cal.id_matricula = ?
    ORDER BY asig.nombre, c.nombre
"""

SELECT_CALIFICACIONES_BY_CLASE_CONVOCATORIA = """
    SELECT cal.*, m.id_alumno, a.nombre, a.apellidos, a.dni
    FROM calificaciones cal
    JOIN matriculas m ON cal.id_matricula = m.id_matricula
    JOIN alumnos a ON m.id_alumno = a.id_alumno
    WHERE cal.id_clase = ? AND cal.id_convocatoria = ?
    ORDER BY a.apellidos, a.nombre
"""

SELECT_CALIFICACION_BY_ID = "SELECT * FROM calificaciones WHERE id_calificacion = ?"

UPDATE_CALIFICACION = """
    UPDATE calificaciones 
    SET nota = ?, observaciones = ?
    WHERE id_calificacion = ?
"""

DELETE_CALIFICACION = "DELETE FROM calificaciones WHERE id_calificacion = ?"
