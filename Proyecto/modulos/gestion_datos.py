"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python

Módulo para gestión de estructuras de datos
"""

# IMPORT DE MODULOS
import json
from datetime import datetime

#REGISTRA NUEVO PACIENTE EN SISTEMA
def registrar_nuevo_paciente(usuarios, pacientes):
    from modulos.datos_basicos import capturar_datos_paciente
    
    datos = capturar_datos_paciente()
    rut = datos['rut']
    
    if rut in usuarios:
        print("""
==========================
= RUT ya está registrado =
==========================
              """)
        return False
    
    #AGREGA USUARIO
    usuarios[rut] = {
        "nombre": datos['nombre'],
        "apellido": datos['apellido'],
        "usuario": "paciente",
        "edad": datos['edad'],
        "tipo_sangre": datos['tipo_sangre'],
        "alergias": datos['alergias']
    }
    
    #MAS DATOS
    pacientes[rut] = datos
    
    print(f"Paciente {datos['nombre']} {datos['apellido']} registrado exitosamente")
    return True

#BUSCAR USUARIO
def buscar_usuario(usuarios):
    print("""
====================
= BUSCAR USUARIO =
====================
    """)

    rut = input("Ingrese RUT del usuario: ").strip()

    if rut in usuarios:
        usuario = usuarios[rut]

        print(f"""
========================
= USUARIO ENCONTRADO =
========================

              
Nombre   : {usuario.get('nombre')}  
Apellido : {usuario.get('apellido')}
RUT      : {rut}
Tipo     : {usuario.get('usuario')}
Edad     : {usuario.get('edad', 'No registrada')}
              """)
    else:
        print("Usuario no encontrado.")

#PACIENTES ASIGNADOS POR DOCTOR
def listar_pacientes_doctor(doctor, pacientes):
    print(f"""
======================
= LISTA DE PACIENTES =
======================

Dr. {doctor['apellido']}:
            """)
    
    if not pacientes:
        print("No hay pacientes registrados")
        return
    
    for i, (rut, paciente) in enumerate(pacientes.items(), 1):
        print(f"""
{i}. 
Nombre: {paciente['nombre']} {paciente['apellido']}
RUT: {rut}
Edad: {paciente['edad']}
Tipo sangre: {paciente['tipo_sangre']}
Alergias: {', '.join(paciente['alergias']) if paciente['alergias'] else 'Ninguna'}
                """)

#BUSCA POR RUT (PACIETE)
def buscar_paciente_rut(pacientes):
    rut = input("Ingrese RUT del paciente: ").strip()
    
    if rut in pacientes:
        paciente = pacientes[rut]
        print("""
============================
= INFORMACIÓN DEL PACIENTE =
============================
                """)
        mostrar_info_paciente(paciente)
    else:
        print("Paciente no encontrado")

#INFO PACIENTE
def mostrar_info_paciente(paciente):
    print(f"""
Nombre: {paciente['nombre']} {paciente['apellido']}
Edad: {paciente['edad']} años
Tipo de sangre: {paciente.get('tipo_sangre', 'No registrado')}
Alergias: {', '.join(paciente.get('alergias', [])) or 'Ninguna'}
            """)
    
    #POR EDAD
    from modulos.validaciones import clasificar_edad
    clasificacion = clasificar_edad(paciente['edad'])
    print(f"Clasificación: {clasificacion}")
    
    #HISTORIAL
    historial = paciente.get('historial', [])
    if historial:
        print("""
===============================
= HISTORIAL CLÍNICO COMPLETO: =
===============================
              """)
        for i, nota in enumerate(historial, 1):
            print(f"{i:2d}. {nota}")
        print(f"Total: {len(historial)} registros")
    else:
        print("""
====================
= NO HAY HISTORIAL =
====================
              """)

#ENTRADAS HISTORIAL
def agregar_nota_historial(pacientes):
    rut = input("RUT del paciente: ").strip()
    
    if rut not in pacientes:
        print("Paciente no encontrado")
        return
    
    paciente = pacientes[rut]
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
    nota = input("Ingreso historial: ").strip()
    
    nota_completa = f"[{fecha}] {nota}"
    paciente.setdefault('historial', []).append(nota_completa)
    
    print("Nota agregada al historial")

#HORAS MEDICAS
def ver_citas_dia(citas):
    hoy = datetime.now().strftime("%d/%m/%Y")
    citas_hoy = [c for c in citas if c.get('fecha') == hoy]
    
    print(f"Citas para hoy ({hoy})")
    
    if not citas_hoy:
        print("No hay citas programadas para hoy")
        return
    
    for i, cita in enumerate(citas_hoy, 1):
        print(f"""
{i}.
Hora: {cita['hora']}
Paciente: {cita.get('rut_paciente', 'No especificado')}
Motivo: {cita['motivo']}
Prioridad: {cita['prioridad']}
Estado: {cita['estado']}
                """)

#RECETAS/MEDICAMNTOS
def recetar_medicamento(doctor, pacientes):
    rut = input("RUT del paciente: ").strip()
    
    if rut not in pacientes:
        print("Paciente no encontrado")
        return
    
    paciente = pacientes[rut]
    medicamento = input("Nombre del medicamento: ").strip()
    dosis = input("Dosis (ej: 500mg cada 8 horas): ").strip()
    duracion = input("Duración del tratamiento: ").strip()
    
    #VALIDACION
    from modulos.validaciones import puede_recetar_medicamento
    if puede_recetar_medicamento(doctor, paciente, medicamento):
        #AGREGAR MEDICAMENTO
        receta = {
            'medicamento': medicamento,
            'dosis': dosis,
            'duracion': duracion,
            'fecha': datetime.now().strftime("%d/%m/%Y"),
            'doctor': f"Dr. {doctor['apellido']}"
        }
        
        paciente.setdefault('medicamentos', []).append(receta)
        
        #ENTRADA HISTORIAL (RECETA)
        nota = f"Recetado {medicamento} - {dosis} por {duracion}"
        paciente.setdefault('historial', []).append(f"[{datetime.now().strftime('%d/%m/%Y')}] {nota}")
        
        print("Medicamento recetado exitosamente")
    else:
        print("No se puede recetar este medicamento")

#HISTORIAL MEDICAMENTOS
def ver_medicamentos_paciente(paciente):
    medicamentos = paciente.get('medicamentos', [])
    print("""
==========================
= MEDICAMENTOS RECETADOS =
==========================
          """)
    
    if not medicamentos:
        print("No hay medicamentos recetados")
        return
    
    for i, med in enumerate(medicamentos, 1):
        print(f"""
{i}. {med['medicamento']}")
Dosis: {med['dosis']}
Duración: {med['duracion']}
Fecha: {med['fecha']}
Recetado por: {med['doctor']}
                """)

#INFO DOCTOR
def estadisticas_doctor(doctor, pacientes, citas):
    print(f"Dr. {doctor['apellido']}")
    pacientes_atendidos = set()
    for cita in citas:
        if cita.get('doctor') == doctor['nombre']:
            pacientes_atendidos.add(cita.get('rut_paciente'))
    print(f"""
Pacientes atendidos: {len(pacientes_atendidos)}
Total citas: {len([c for c in citas if c.get('doctor') == doctor['nombre']])}
Especialidad: {doctor.get('especialidad', 'General')}
            """)

#REGISTRO DE DOC AL SISTEMA
def registrar_nuevo_doctor(usuarios):
    print("""
============================
= REGISTRO DE NUEVO DOCTOR =
============================
          """)
    rut = input("RUT: ").strip()
    if rut in usuarios:
        print("RUT ya está registrado")
        return
    
    nombre = input("Nombre: ").strip().title()
    apellido = input("Apellido: ").strip().title()
    especialidad = input("Especialidad: ").strip().title()
    licencia = input("N° Licencia: ").strip()
        
    usuarios[rut] = {
        "nombre": nombre,
        "apellido": apellido,
        "usuario": "Doctor",
        "especialidad": especialidad,
        "licencia": licencia,
        "pacientes_atendidos": 0
    }
    
    print(f"Dr. {apellido} registrado exitosamente")

#LISTAR TODOS LOS USUARIOS
def listar_todos_usuarios(usuarios):
    print("""
===============================
= LISTA DE TODOS LOS USUARIOS =
===============================
          """)
    for rut, datos in usuarios.items():
        tipo = "DOCTOR" if datos.get('usuario') == 'Doctor' else "PACIENTE"
        print(f"""
{tipo} - {datos['nombre']} {datos['apellido']} ({rut}
Tipo: {datos.get('usuario', 'No especificado')}
                """)
        if datos.get('usuario') == 'Doctor':
            print(f"Especialidad: {datos.get('especialidad', 'General')}")
        else:
            print(f"Edad: {datos.get('edad', 'No registrada')}")
            print(f"Tipo sangre: {datos.get('tipo_sangre', 'No registrado')}")
        

#EMAIL
def obtener_emails_unicos(usuarios):
    emails = set()
    for usuario in usuarios.values():
        if 'email' in usuario:
            emails.add(usuario['email'])
    return emails

#MEDICAMENTOS
def medicamentos_utilizados(pacientes):
    medicamentos = set()
    for paciente in pacientes.values():
        for med in paciente.get('medicamentos', []):
            medicamentos.add(med['medicamento'].lower())
    return medicamentos