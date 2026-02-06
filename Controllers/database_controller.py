import os
import sqlite3
from datetime import datetime

from database.queries import *


class DatabaseController:
    def __init__(self):
        self._crear_bd()

    def _crear_bd(self) -> bool:
        bd_nueva = not os.path.exists(DB_PATH)
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            # Crear todas las tablas
            cursor.execute(CREATE_TABLE_ADMINS)
            cursor.execute(CREATE_TABLE_ALUMNOS)
            cursor.execute(CREATE_TABLE_PROFESORES)
            cursor.execute(CREATE_TABLE_DIRECCION)
            cursor.execute(CREATE_TABLE_AULAS)
            cursor.execute(CREATE_TABLE_MATERIALES)
            cursor.execute(CREATE_TABLE_ASIGNATURAS)
            cursor.execute(CREATE_TABLE_CLASES)
            cursor.execute(CREATE_TABLE_MATRICULAS)
            cursor.execute(CREATE_TABLE_CONVOCATORIAS)
            cursor.execute(CREATE_TABLE_CALIFICACIONES)
            conn.commit()

        if bd_nueva:
            self._carga_inicial()

    def login_admin(self, username, password) -> bool:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ADMIN, (username, password))
            usuario = cursor.fetchone()
            return usuario is not None

    def _carga_inicial(self):
        """Carga datos iniciales en la base de datos"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            # Admin por defecto
            cursor.execute(INSERT_ADMIN, ('dani', '1234'))
            
            # Convocatorias por defecto para el año actual
            anio_actual = f"{datetime.now().year}-{datetime.now().year + 1}"
            convocatorias = [
                ("1ª Evaluación", anio_actual, "2025-09-01", "2025-12-20"),
                ("2ª Evaluación", anio_actual, "2026-01-07", "2026-03-31"),
                ("Final", anio_actual, "2026-04-01", "2026-06-23"),
                ("Extraordinaria", anio_actual, "2026-06-24", "2026-09-30")
            ]
            for conv in convocatorias:
                cursor.execute(INSERT_CONVOCATORIA, conv)
            
            conn.commit()
    
    # ==================== MÉTODOS ALUMNOS ====================
    
    def crear_alumno(self, alumno) -> int:
        """Crea un nuevo alumno en la BD"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_ALUMNO, (
                    alumno.nombre, alumno.apellidos, alumno.dni,
                    alumno.fecha_nacimiento, alumno.telefono, alumno.email,
                    alumno.direccion, 1 if alumno.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Error: El DNI ya existe en la base de datos")
        except Exception as e:
            raise Exception(f"Error al crear alumno: {str(e)}")
    
    def obtener_todos_alumnos(self) -> list:
        """Obtiene todos los alumnos activos"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_ALUMNOS)
            return cursor.fetchall()
    
    def obtener_alumno_por_id(self, id_alumno) -> tuple:
        """Obtiene un alumno por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALUMNO_BY_ID, (id_alumno,))
            return cursor.fetchone()
    
    def obtener_alumno_por_dni(self, dni) -> tuple:
        """Obtiene un alumno por su DNI"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALUMNO_BY_DNI, (dni,))
            return cursor.fetchone()
    
    def actualizar_alumno(self, alumno) -> bool:
        """Actualiza un alumno existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_ALUMNO, (
                    alumno.nombre, alumno.apellidos, alumno.dni,
                    alumno.fecha_nacimiento, alumno.telefono, alumno.email,
                    alumno.direccion, 1 if alumno.activo else 0, alumno.id_alumno
                ))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            raise ValueError("Error: El DNI ya existe en otro registro")
        except Exception as e:
            raise Exception(f"Error al actualizar alumno: {str(e)}")
    
    def eliminar_alumno(self, id_alumno) -> bool:
        """Marca un alumno como inactivo"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_ALUMNO, (id_alumno,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS PROFESORES ====================
    
    def crear_profesor(self, profesor) -> int:
        """Crea un nuevo profesor en la BD"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_PROFESOR, (
                    profesor.nombre, profesor.apellidos, profesor.dni,
                    profesor.telefono, profesor.email, profesor.especialidad,
                    1 if profesor.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Error: El DNI ya existe en la base de datos")
        except Exception as e:
            raise Exception(f"Error al crear profesor: {str(e)}")
    
    def obtener_todos_profesores(self) -> list:
        """Obtiene todos los profesores activos"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_PROFESORES)
            return cursor.fetchall()
    
    def obtener_profesor_por_id(self, id_profesor) -> tuple:
        """Obtiene un profesor por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_PROFESOR_BY_ID, (id_profesor,))
            return cursor.fetchone()
    
    def actualizar_profesor(self, profesor) -> bool:
        """Actualiza un profesor existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_PROFESOR, (
                    profesor.nombre, profesor.apellidos, profesor.dni,
                    profesor.telefono, profesor.email, profesor.especialidad,
                    1 if profesor.activo else 0, profesor.id_profesor
                ))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            raise ValueError("Error: El DNI ya existe en otro registro")
        except Exception as e:
            raise Exception(f"Error al actualizar profesor: {str(e)}")
    
    def eliminar_profesor(self, id_profesor) -> bool:
        """Marca un profesor como inactivo"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_PROFESOR, (id_profesor,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS DIRECCION ====================
    
    def crear_direccion(self, direccion) -> int:
        """Crea un nuevo miembro de dirección"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_DIRECCION, (
                    direccion.id_profesor, direccion.cargo, direccion.fecha_inicio,
                    direccion.fecha_fin, 1 if direccion.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            raise Exception(f"Error al crear dirección: {str(e)}")
    
    def obtener_toda_direccion(self) -> list:
        """Obtiene todos los miembros de dirección activos"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_DIRECCION)
            return cursor.fetchall()
    
    def obtener_direccion_por_id(self, id_direccion) -> tuple:
        """Obtiene un miembro de dirección por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_DIRECCION_BY_ID, (id_direccion,))
            return cursor.fetchone()
    
    def actualizar_direccion(self, direccion) -> bool:
        """Actualiza un miembro de dirección existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_DIRECCION, (
                    direccion.id_profesor, direccion.cargo, direccion.fecha_inicio,
                    direccion.fecha_fin, 1 if direccion.activo else 0, direccion.id_direccion
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar dirección: {str(e)}")
    
    def eliminar_direccion(self, id_direccion) -> bool:
        """Marca un miembro de dirección como inactivo"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_DIRECCION, (id_direccion,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS AULAS ====================
    
    def crear_aula(self, aula) -> int:
        """Crea una nueva aula"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_AULA, (
                    aula.numero, aula.capacidad, aula.tipo,
                    aula.equipamiento, 1 if aula.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Error: El número de aula ya existe")
        except Exception as e:
            raise Exception(f"Error al crear aula: {str(e)}")
    
    def obtener_todas_aulas(self) -> list:
        """Obtiene todas las aulas activas"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_AULAS)
            return cursor.fetchall()
    
    def obtener_aula_por_id(self, id_aula) -> tuple:
        """Obtiene un aula por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_AULA_BY_ID, (id_aula,))
            return cursor.fetchone()
    
    def actualizar_aula(self, aula) -> bool:
        """Actualiza un aula existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_AULA, (
                    aula.numero, aula.capacidad, aula.tipo,
                    aula.equipamiento, 1 if aula.activo else 0, aula.id_aula
                ))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            raise ValueError("Error: El número de aula ya existe en otro registro")
        except Exception as e:
            raise Exception(f"Error al actualizar aula: {str(e)}")
    
    def eliminar_aula(self, id_aula) -> bool:
        """Marca un aula como inactiva"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_AULA, (id_aula,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS MATERIALES ====================
    
    def crear_material(self, material) -> int:
        """Crea un nuevo material"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_MATERIAL, (
                    material.nombre, material.descripcion, material.cantidad,
                    material.id_aula, material.estado
                ))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            raise Exception(f"Error al crear material: {str(e)}")
    
    def obtener_todos_materiales(self) -> list:
        """Obtiene todos los materiales"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_MATERIALES)
            return cursor.fetchall()
    
    def obtener_material_por_id(self, id_material) -> tuple:
        """Obtiene un material por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_MATERIAL_BY_ID, (id_material,))
            return cursor.fetchone()
    
    def obtener_materiales_por_aula(self, id_aula) -> list:
        """Obtiene todos los materiales de un aula"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_MATERIALES_BY_AULA, (id_aula,))
            return cursor.fetchall()
    
    def actualizar_material(self, material) -> bool:
        """Actualiza un material existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_MATERIAL, (
                    material.nombre, material.descripcion, material.cantidad,
                    material.id_aula, material.estado, material.id_material
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar material: {str(e)}")
    
    def eliminar_material(self, id_material) -> bool:
        """Elimina un material"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_MATERIAL, (id_material,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS ASIGNATURAS ====================
    
    def crear_asignatura(self, asignatura) -> int:
        """Crea una nueva asignatura"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_ASIGNATURA, (
                    asignatura.nombre, asignatura.departamento, asignatura.curso,
                    asignatura.horas_semanales, 1 if asignatura.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            raise Exception(f"Error al crear asignatura: {str(e)}")
    
    def obtener_todas_asignaturas(self) -> list:
        """Obtiene todas las asignaturas activas"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_ASIGNATURAS)
            return cursor.fetchall()
    
    def obtener_asignatura_por_id(self, id_asignatura) -> tuple:
        """Obtiene una asignatura por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ASIGNATURA_BY_ID, (id_asignatura,))
            return cursor.fetchone()
    
    def actualizar_asignatura(self, asignatura) -> bool:
        """Actualiza una asignatura existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_ASIGNATURA, (
                    asignatura.nombre, asignatura.departamento, asignatura.curso,
                    asignatura.horas_semanales, 1 if asignatura.activo else 0, 
                    asignatura.id_asignatura
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar asignatura: {str(e)}")
    
    def eliminar_asignatura(self, id_asignatura) -> bool:
        """Marca una asignatura como inactiva"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_ASIGNATURA, (id_asignatura,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS CLASES ====================
    
    def crear_clase(self, clase) -> int:
        """Crea una nueva clase"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CLASE, (
                    clase.id_profesor, clase.id_aula, clase.id_asignatura,
                    clase.anio_academico, clase.horario
                ))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            raise Exception(f"Error al crear clase: {str(e)}")
    
    def obtener_todas_clases(self) -> list:
        """Obtiene todas las clases"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_CLASES)
            return cursor.fetchall()
    
    def obtener_clase_por_id(self, id_clase) -> tuple:
        """Obtiene una clase por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CLASE_BY_ID, (id_clase,))
            return cursor.fetchone()
    
    def obtener_clases_por_anio(self, anio_academico) -> list:
        """Obtiene todas las clases de un año académico"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CLASES_BY_ANIO, (anio_academico,))
            return cursor.fetchall()
    
    def actualizar_clase(self, clase) -> bool:
        """Actualiza una clase existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_CLASE, (
                    clase.id_profesor, clase.id_aula, clase.id_asignatura,
                    clase.anio_academico, clase.horario, clase.id_clase
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar clase: {str(e)}")
    
    def eliminar_clase(self, id_clase) -> bool:
        """Elimina una clase"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_CLASE, (id_clase,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS MATRICULAS ====================
    
    def crear_matricula(self, matricula) -> int:
        """Crea una nueva matrícula"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_MATRICULA, (
                    matricula.id_alumno, matricula.anio_academico,
                    matricula.fecha_matricula, 1 if matricula.activo else 0
                ))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Error: El alumno ya tiene matrícula para este año académico")
        except Exception as e:
            raise Exception(f"Error al crear matrícula: {str(e)}")
    
    def obtener_todas_matriculas(self) -> list:
        """Obtiene todas las matrículas activas"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_MATRICULAS)
            return cursor.fetchall()
    
    def obtener_matricula_por_id(self, id_matricula) -> tuple:
        """Obtiene una matrícula por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_MATRICULA_BY_ID, (id_matricula,))
            return cursor.fetchone()
    
    def obtener_matriculas_por_alumno(self, id_alumno) -> list:
        """Obtiene todas las matrículas de un alumno"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_MATRICULAS_BY_ALUMNO, (id_alumno,))
            return cursor.fetchall()
    
    def obtener_matriculas_por_anio(self, anio_academico) -> list:
        """Obtiene todas las matrículas de un año académico"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_MATRICULAS_BY_ANIO, (anio_academico,))
            return cursor.fetchall()
    
    def actualizar_matricula(self, matricula) -> bool:
        """Actualiza una matrícula existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_MATRICULA, (
                    matricula.id_alumno, matricula.anio_academico,
                    matricula.fecha_matricula, 1 if matricula.activo else 0,
                    matricula.id_matricula
                ))
                conn.commit()
                return cursor.rowcount > 0
        except sqlite3.IntegrityError:
            raise ValueError("Error: El alumno ya tiene matrícula para este año académico")
        except Exception as e:
            raise Exception(f"Error al actualizar matrícula: {str(e)}")
    
    def eliminar_matricula(self, id_matricula) -> bool:
        """Marca una matrícula como inactiva"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_MATRICULA, (id_matricula,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS CONVOCATORIAS ====================
    
    def crear_convocatoria(self, convocatoria) -> int:
        """Crea una nueva convocatoria"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CONVOCATORIA, (
                    convocatoria.nombre, convocatoria.anio_academico,
                    convocatoria.fecha_inicio, convocatoria.fecha_fin
                ))
                conn.commit()
                return cursor.lastrowid
        except Exception as e:
            raise Exception(f"Error al crear convocatoria: {str(e)}")
    
    def obtener_todas_convocatorias(self) -> list:
        """Obtiene todas las convocatorias"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_ALL_CONVOCATORIAS)
            return cursor.fetchall()
    
    def obtener_convocatoria_por_id(self, id_convocatoria) -> tuple:
        """Obtiene una convocatoria por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CONVOCATORIA_BY_ID, (id_convocatoria,))
            return cursor.fetchone()
    
    def obtener_convocatorias_por_anio(self, anio_academico) -> list:
        """Obtiene todas las convocatorias de un año académico"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CONVOCATORIAS_BY_ANIO, (anio_academico,))
            return cursor.fetchall()
    
    def actualizar_convocatoria(self, convocatoria) -> bool:
        """Actualiza una convocatoria existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_CONVOCATORIA, (
                    convocatoria.nombre, convocatoria.anio_academico,
                    convocatoria.fecha_inicio, convocatoria.fecha_fin,
                    convocatoria.id_convocatoria
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar convocatoria: {str(e)}")
    
    def eliminar_convocatoria(self, id_convocatoria) -> bool:
        """Elimina una convocatoria"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_CONVOCATORIA, (id_convocatoria,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS CALIFICACIONES ====================
    
    def crear_calificacion(self, calificacion) -> int:
        """Crea una nueva calificación"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(INSERT_CALIFICACION, (
                    calificacion.id_matricula, calificacion.id_clase,
                    calificacion.id_convocatoria, calificacion.nota,
                    calificacion.observaciones
                ))
                conn.commit()
                return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Error: Ya existe una calificación para esta matrícula, clase y convocatoria")
        except Exception as e:
            raise Exception(f"Error al crear calificación: {str(e)}")
    
    def obtener_calificaciones_por_matricula(self, id_matricula) -> list:
        """Obtiene todas las calificaciones de una matrícula"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CALIFICACIONES_BY_MATRICULA, (id_matricula,))
            return cursor.fetchall()
    
    def obtener_calificaciones_por_clase_convocatoria(self, id_clase, id_convocatoria) -> list:
        """Obtiene todas las calificaciones de una clase en una convocatoria"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CALIFICACIONES_BY_CLASE_CONVOCATORIA, (id_clase, id_convocatoria))
            return cursor.fetchall()
    
    def obtener_calificacion_por_id(self, id_calificacion) -> tuple:
        """Obtiene una calificación por su ID"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(SELECT_CALIFICACION_BY_ID, (id_calificacion,))
            return cursor.fetchone()
    
    def actualizar_calificacion(self, calificacion) -> bool:
        """Actualiza una calificación existente"""
        try:
            with sqlite3.connect(DB_PATH) as conn:
                cursor = conn.cursor()
                cursor.execute(UPDATE_CALIFICACION, (
                    calificacion.nota, calificacion.observaciones,
                    calificacion.id_calificacion
                ))
                conn.commit()
                return cursor.rowcount > 0
        except Exception as e:
            raise Exception(f"Error al actualizar calificación: {str(e)}")
    
    def eliminar_calificacion(self, id_calificacion) -> bool:
        """Elimina una calificación"""
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(DELETE_CALIFICACION, (id_calificacion,))
            conn.commit()
            return cursor.rowcount > 0
    
    # ==================== MÉTODOS AUXILIARES ====================
    
    def importar_materiales_desde_archivo(self, ruta_archivo) -> tuple:
        """
        Importa materiales desde un archivo CSV
        Formato esperado: nombre,descripcion,cantidad,id_aula,estado
        Retorna: (cantidad_importados, errores)
        """
        importados = 0
        errores = []
        
        try:
            with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
                # Saltar la primera línea si es el encabezado
                lineas = archivo.readlines()
                if lineas[0].lower().startswith('nombre'):
                    lineas = lineas[1:]
                
                for idx, linea in enumerate(lineas, start=2):
                    try:
                        partes = linea.strip().split(',')
                        if len(partes) < 5:
                            errores.append(f"Línea {idx}: Formato incorrecto")
                            continue
                        
                        nombre = partes[0].strip()
                        descripcion = partes[1].strip()
                        cantidad = int(partes[2].strip())
                        id_aula = int(partes[3].strip()) if partes[3].strip() else None
                        estado = partes[4].strip()
                        
                        with sqlite3.connect(DB_PATH) as conn:
                            cursor = conn.cursor()
                            cursor.execute(INSERT_MATERIAL, (nombre, descripcion, cantidad, id_aula, estado))
                            conn.commit()
                        
                        importados += 1
                    except Exception as e:
                        errores.append(f"Línea {idx}: {str(e)}")
        
        except FileNotFoundError:
            errores.append("Archivo no encontrado")
        except Exception as e:
            errores.append(f"Error al leer archivo: {str(e)}")
        
        return (importados, errores)
