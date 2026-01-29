"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python

Módulo para menús interactivos
"""

# IMPORT DE MODULOS
import modulos.gestion_datos as gestion
import modulos.datos_basicos as datos
import modulos.validaciones as validaciones


#MENU USUARIO DOCTOR
def menu_doctor(usuarios, pacientes, citas, rut_doctor):
    doctor = usuarios[rut_doctor]
    
    while True:
        print(f"""
================
= PANEL DOCTOR =
================
Dr. {doctor['apellido']}:
              
1. Ver mis pacientes
2. Agendar nueva cita
3. Ver citas del día
4. Agregar nota al historial
5. Buscar paciente por RUT
6. Recetar medicamento
7. Ver estadísticas
8. Cerrar sesión
              """)
        opcion = input("Favor ingresar opción (1-8): ").strip()
        if opcion == '1':
            gestion.listar_pacientes_doctor(doctor, pacientes)
        elif opcion == '2':
            nueva_cita = datos.capturar_datos_cita()
            citas.append(nueva_cita)
            print("Cita agendada exitosamente")
        elif opcion == '3':
            gestion.ver_citas_dia(citas)
        elif opcion == '4':
            gestion.agregar_nota_historial(pacientes)
        elif opcion == '5':
            gestion.buscar_paciente_rut(pacientes)
        elif opcion == '6':
            gestion.recetar_medicamento(doctor, pacientes)
        elif opcion == '7':
            gestion.estadisticas_doctor(doctor, pacientes, citas)
        elif opcion == '8':
            print("Cerrando sesión...")
            break
        else:
            print("Ingrese una opcion valida.")

#MENU USUARIO PACIENTE
def menu_paciente(usuarios, citas, rut_paciente):
    paciente = usuarios[rut_paciente]
    
    while True:
        print(f"""
==================
= PANEL PACIENTE =
==================
{paciente['nombre']} {paciente['apellido']}:

1. Ver mi información
2. Ver mi historial médico
3. Ver mis citas programadas
4. Solicitar nueva cita
5. Ver medicamentos recetados
6. Actualizar mis datos
7. Cerrar sesión
              """)
        
        opcion = input("Favor ingresar opción (1-7): ").strip()
        if opcion == '1':
            gestion.mostrar_info_paciente(paciente)
        elif opcion == '2':
            gestion.ver_historial_paciente(paciente)
        elif opcion == '3':
            gestion.ver_citas_paciente(citas, rut_paciente)
        elif opcion == '4':
            nueva_cita = datos.capturar_datos_cita()
            nueva_cita['rut_paciente'] = rut_paciente
            citas.append(nueva_cita)
            print("Cita agendada exitosamente")
        elif opcion == '5':
            gestion.ver_medicamentos_paciente(paciente)
        elif opcion == '6':
            gestion.actualizar_datos_paciente(paciente)
        elif opcion == '7':
            print("Cerrando sesión...")
            break
        else:
            print("Ingrese una opcion valida.")

#MENU USUARIO ADMINISTRADOR
def menu_administrador(usuarios, pacientes, citas):
    while True:
        print("""
=======================
= PANEL ADMINISTRADOR =
=======================

1. Registrar nuevo doctor
2. Ver todos los usuarios
3. Ver todas las citas
4. Generar reporte estadístico
5. Buscar usuario
6. Exportar datos
7. Cerrar sesión
              """)
        
        opcion = input("Favor ingresar opción (1-7): ").strip()
        if opcion == '1':
            gestion.registrar_nuevo_doctor(usuarios)
        elif opcion == '2':
            gestion.listar_todos_usuarios(usuarios)
        elif opcion == '3':
            gestion.listar_todas_citas(citas)
        elif opcion == '4':
            generar_reporte_estadistico(usuarios, pacientes, citas)
        elif opcion == '5':
            gestion.buscar_usuario(usuarios)
        elif opcion == '6':
            gestion.exportar_datos(usuarios, pacientes, citas)
        elif opcion == '7':
            print("Cerrando sesión...")
            break
        else:
            print("Ingrese una opcion valida.")

#ESTADISTICAS
def generar_reporte_estadistico(usuarios, citas):
    total_usuarios = len(usuarios)
    total_pacientes = sum(1 for u in usuarios.values() if u.get('usuario') == 'paciente')
    total_doctores = sum(1 for u in usuarios.values() if u.get('usuario') == 'Doctor')
    citas_programadas = sum(1 for c in citas if c.get('estado') == 'Programada')
    
    print(f"""
=======================
= REPORTE ESTADÍSTICO =
=======================
          
Total usuarios: {total_usuarios}
Total pacientes: {total_pacientes}
Total doctores: {total_doctores}
Citas programadas: {citas_programadas}
          """)
    
    #POR EDAD
    edades = [u.get('edad', 0) for u in usuarios.values() if u.get('edad')]
    if edades:
        print(f"""
Edad promedio: {sum(edades)/len(edades):.1f} años
Paciente más joven: {min(edades)} años
Paciente mayor: {max(edades)} años
                """)