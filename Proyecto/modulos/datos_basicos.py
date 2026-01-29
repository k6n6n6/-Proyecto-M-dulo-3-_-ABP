"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python

Módulo para funciones básicas de captura de datos
"""
# IMPORT DE MODULOS
from datetime import datetime

#PARA REGISTRAR DATOS DE NUEVO PACIENTE
def capturar_datos_paciente():
    print("""
================================          
= REGISTRO DE NUEVO PACIENTE") =
================================
          """)
    rut = input("RUT (ej: 12.345.678-9): ").strip()
    nombre = input("Nombre: ").strip().title()
    apellido = input("Apellido: ").strip().title()
    
    while True:
        try:
            edad = int(input("Edad: "))
            if 0 <= edad <= 120:
                break
            print("En teoria deberias tener entre 0 y 120 años...")
        except ValueError:
            print("Ingrese numero valido porfavor")
    
    tipo_sangre = input("Tipo de sangre (ej: O+, A-): ").strip().upper()
    alergias = input("Alguna alergia? (si ingresara mas de una, favor separar por comas(",")): ").strip()
    alergias_lista = [a.strip() for a in alergias.split(',')] if alergias else []
    
    return {
        "rut": rut,
        "nombre": nombre,
        "apellido": apellido,
        "edad": edad,
        "tipo_sangre": tipo_sangre,
        "alergias": alergias_lista,
        "historial": [],
        #HORA EXACTA DEL REGISTRO; PARA FUTURAS AUDITORIAS
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "activo": True
    }

#PARA REGISTRAR DATOS DE NUEVA CITA
def capturar_datos_cita():
    from datetime import datetime
    print("""
======================
= AGENDAR NUEVA CITA =
======================
          """)
    rut_paciente = input("RUT del paciente: ").strip()
    
    while True:
        fecha = input("Fecha (DD/MM/AAAA): ").strip()
        hora = input("Hora (HH:MM): ").strip()
        
        #VALIDACION DE FECHA
        if len(fecha) == 10 and len(hora) == 5:
            break
        print("""
================================================
= Formato incorrecto. Use DD/MM/AAAA y HH:MM") =
================================================
              """)
    motivo = input("Motivo de la cita: ").strip()
    prioridad = input("Prioridad (Alta/Media/Baja): ").strip().title()
    
    return {
        "id": datetime.now().strftime("%Y%m%d%H%M%S"),
        "rut_paciente": rut_paciente,
        "fecha": fecha,
        "hora": hora,
        "motivo": motivo,
        "prioridad": prioridad,
        "estado": "Programada"  # PROGRAMADA/COMPLETADA/CANCELADA
    }