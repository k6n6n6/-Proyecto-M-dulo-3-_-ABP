"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python

Funciones útiles y auxiliares para el sistema
"""
# IMPORT DE MODULOS
import os
from datetime import datetime

#LIMPIAR CONSOLA
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

#FORMATO FECHA
def formatear_fecha(fecha_str):
    try:
        fecha = datetime.strptime(fecha_str, "%d/%m/%Y")
        return fecha.strftime("%A %d de %B de %Y")
    except:
        return fecha_str

#INDICE DE MASA CORPORAL (IMC)
def calcular_imc(peso, altura):
    if altura <= 0:
        return None
    
    imc = peso / (altura ** 2)
    
    if imc < 18.5:
        clasificacion = "Bajo peso"
    elif 18.5 <= imc < 25:
        clasificacion = "Normal"
    elif 25 <= imc < 30:
        clasificacion = "Sobrepeso"
    else:
        clasificacion = "Obesidad"
    
    return {
        "imc": round(imc, 2),
        "clasificacion": clasificacion
    }

#FORMATO EMAIL
def validar_email(email):
    return '@' in email and '.' in email.split('@')[-1]

#CREAION ID PARA REGISTRO
def crear_id_unico(prefijo=""):
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S%f")
    return f"{prefijo}{timestamp}"

#BARRA DE PROGRESO  PA DARLE MAS COLOR
def mostrar_progreso(actual, total, mensaje="Procesando"):
    porcentaje = (actual / total) * 100
    barra = "█" * int(porcentaje / 5) + "░" * (20 - int(porcentaje / 5))
    print(f"\r{mensaje}: [{barra}] {porcentaje:.1f}%", end="", flush=True)
    
    if actual == total:
        print()



#FUNCIONES RECURSIVAS
def buscar_rut_recursivo(usuarios, rut_buscar, index=0):
    if index >= len(usuarios):
        return None
    
    rut_actual = list(usuarios.keys())[index]
    if rut_actual == rut_buscar:
        return usuarios[rut_actual]
    
    return buscar_rut_recursivo(usuarios, rut_buscar, index + 1)

#CALCULA FACTORIAL
def factorial_recursivo(n):
    if n <= 1:
        return 1
    return n * factorial_recursivo(n - 1)

#RANGO DE EDAD PACIENTES
def contar_pacientes_por_edad(pacientes, min_edad, max_edad, index=0, contador=0):
    if index >= len(pacientes):
        return contador
    
    paciente = list(pacientes.values())[index]
    edad = paciente.get('edad', 0)
    
    if min_edad <= edad <= max_edad:
        contador += 1
    
    return contar_pacientes_por_edad(pacientes, min_edad, max_edad, index + 1, contador)