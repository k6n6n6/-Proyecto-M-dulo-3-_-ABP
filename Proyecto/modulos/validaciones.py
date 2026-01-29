"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python

Módulo para validaciones y lógica condicional
"""

#VALIDA FORMATO RUT
def validar_rut(rut):
    if not rut or '-' not in rut:
        return False
    try:
        cuerpo, digito = rut.split('-')
        return len(cuerpo.replace('.', '')) >= 7
    except:
        return False

#CLASIFICACIO POR EDAD
def clasificar_edad(edad):
    if edad < 1:
        return "Lactante"
    elif 1 <= edad < 13:
        return "Niño/a"
    elif 13 <= edad < 18:
        return "Adolescente"
    elif 18 <= edad < 36:
        return "Adulto joven"
    elif 36 <= edad < 60:
        return "Adulto"
    elif 60 <= edad < 75:
        return "Adulto mayor"
    elif 75 <= edad < 90:
        return "Tercera edad"
    else:
        return "WOW!!!!!!! ya parale"

#VALIDACIONES PRIORIDAD
def validar_prioridad_cita(prioridad, edad, motivo):
    prioridades_validas = ["Alta", "Media", "Baja"]
    if prioridad not in prioridades_validas:
        return False
    if edad > 70 or "emergencia" in motivo.lower() or "dolor" in motivo.lower():
        return "Alta"
    return prioridad

#VALIDACION ALERGIAS
def paciente_tiene_alergias(paciente, medicamento):
    alergias = paciente.get('alergias', [])
    return any(medicamento.lower() in alergia.lower() for alergia in alergias)

#VALIDACION MEDICAMENTO VS ALERGIAS VS DOC
def puede_recetar_medicamento(doctor, paciente, medicamento):
    if paciente_tiene_alergias(paciente, medicamento):
        print(f"ALERTA: Paciente es alérgico a {medicamento}!!!")
        return False
    especialidad = doctor.get('especialidad', '').lower()
    medicamentos_restringidos = {
        'cardiología': ['betabloqueantes', 'antiarrítmicos'],
        'pediatría': ['tetraciclina', 'aspirina']
    }
    
    if especialidad in medicamentos_restringidos:
        if medicamento.lower() in medicamentos_restringidos[especialidad]:
            print(f"Dr.{doctor['nombre']} puede recetar {medicamento} (especialista en {especialidad})")
            return True
        else:
            print(f"Este medicamento requiere supervisión de {especialidad}")
            return False
    return True