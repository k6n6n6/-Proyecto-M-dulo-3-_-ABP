"""
Sistema de Gestión
Proyecto Módulo 3 ABP
Autor: [Fabian Lucero]
Fecha: [22.01.2026]
Descripción: Sistema para gestionar productos usando Python
"""

# IMPORT DE MODULOS
import modulos.menu as menu
import modulos.validaciones as validaciones
import modulos.gestion_datos as gestion
import modulos.datos_basicos as datos


#DATOS DE ENTRADA
USUARIOS_INICIALES = {

    #PACIENTES
    "16.589.874-5": {
        "nombre": "Susa",
        "apellido": "Nita",
        "usuario": "paciente",
        "edad": 45,
        "tipo_sangre": "O+",
        "alergias": ["penicilina"],
        "historial": ["Consulta general 2023", "Control presión 2024"]
    },

    "12.345.678-9": {
        "nombre": "Alma",
        "apellido": "Clara",
        "usuario": "paciente",
        "edad": 30,
        "tipo_sangre": "A+",
        "alergias": ["polen"],
        "historial": ["Examen sangre 2024"]
    },

    "10.147.213-2": {
        "nombre": "Flaca",
        "apellido": "Mami",
        "usuario": "paciente",
        "edad": 52,
        "tipo_sangre": "B-",
        "alergias": [],
        "historial": ["Chequeo general 2023"]
    },

    "11.223.344-5": {
        "nombre": "Lola",
        "apellido": "Mento",
        "usuario": "paciente",
        "edad": 40,
        "tipo_sangre": "AB+",
        "alergias": ["aspirina"],
        "historial": ["Control diabetes 2024"]
    },

    "7.654.321-0": {
        "nombre": "Perla",
        "apellido": "Fina",
        "usuario": "paciente",
        "edad": 60,
        "tipo_sangre": "O-",
        "alergias": ["mariscos"],
        "historial": ["Electrocardiograma 2023"]
    },

    "14.258.369-7": {
        "nombre": "Nora",
        "apellido": "Digna",
        "usuario": "paciente",
        "edad": 27,
        "tipo_sangre": "A-",
        "alergias": [],
        "historial": ["Control anual 2024"]
    },

    "8.951.753-4": {
        "nombre": "Rocio",
        "apellido": "Montes",
        "usuario": "paciente",
        "edad": 35,
        "tipo_sangre": "B+",
        "alergias": ["ibuprofeno"],
        "historial": ["Consulta traumatología 2023"]
    },

    "10.564.789-2": {
        "nombre": "Sofia",
        "apellido": "Lorencio",
        "usuario": "paciente",
        "edad": 50,
        "tipo_sangre": "O+",
        "alergias": [],
        "historial": ["Mamografía 2024"]
    },

    "13.987.456-1": {
        "nombre": "Esteban",
        "apellido": "Dido",
        "usuario": "paciente",
        "edad": 42,
        "tipo_sangre": "A+",
        "alergias": ["gluten"],
        "historial": ["Consulta nutrición 2024"]
    },

    "15.741.852-6": {
        "nombre": "Cristina",
        "apellido": "Lizada",
        "usuario": "paciente",
        "edad": 33,
        "tipo_sangre": "AB-",
        "alergias": [],
        "historial": ["Ecografía 2023"]
    },

    "17.369.258-4": {
        "nombre": "Silvio",
        "apellido": "Torrente",
        "usuario": "paciente",
        "edad": 29,
        "tipo_sangre": "O+",
        "alergias": ["lácteos"],
        "historial": ["Consulta gastro 2024"]
    },

    "5.963.147-8": {
        "nombre": "Agata",
        "apellido": "Parda",
        "usuario": "paciente",
        "edad": 67,
        "tipo_sangre": "B-",
        "alergias": ["penicilina"],
        "historial": ["Control hipertensión 2023"]
    },

    "7.432.159-2": {
        "nombre": "Leo",
        "apellido": "Jardo",
        "usuario": "paciente",
        "edad": 42,
        "tipo_sangre": "O+",
        "alergias": ["mariscos", "polen"],
        "historial": ["Apéndicitis 2021", "Control anual 2024"]
    },

    "9.876.543-1": {
        "nombre": "Olvido",
        "apellido": "Nada",
        "usuario": "paciente",
        "edad": 35,
        "tipo_sangre": "A+",
        "alergias": ["ibuprofeno"],
        "historial": ["Fractura tibia 2020", "Fisioterapia completada"]
    },

    "3.214.567-5": {
        "nombre": "Ines",
        "apellido": "Perable",
        "usuario": "paciente",
        "edad": 58,
        "tipo_sangre": "AB-",
        "alergias": ["látex"],
        "historial": ["Cirugía de cataratas 2022", "Diabetes tipo 2 controlada"]
    },

    "6.543.219-7": {
        "nombre": "Rafa",
        "apellido": "Elacion",
        "usuario": "paciente",
        "edad": 29,
        "tipo_sangre": "B+",
        "alergias": [],
        "historial": ["Vacunación COVID completa", "Deportista regular"]
    },

    "8.912.345-6": {
        "nombre": "Nestor",
        "apellido": "Ruego",
        "usuario": "paciente",
        "edad": 71,
        "tipo_sangre": "O-",
        "alergias": ["sulfas", "picadura de abeja"],
        "historial": ["Reemplazo de cadera 2019", "Artritis controlada"]
    },

    "2.468.135-9": {
        "nombre": "Paz",
        "apellido": "Cifica",
        "usuario": "paciente",
        "edad": 50,
        "tipo_sangre": "A-",
        "alergias": ["polvo doméstico"],
        "historial": ["Hipercolesterolemia", "Colonoscopía 2023 normal"]
    },

    #DOCTORES
    "6.975.097-4": {
        "nombre": "Don",
        "apellido": "Papi",
        "usuario": "doctor",
        "edad": 74,
        "especialidad": "Cardiología",
        "licencia": "MED-12345",
        "pacientes_atendidos": 1500
    },

    "3.258.741-9": {
        "nombre": "Celio",
        "apellido": "Fonio",
        "usuario": "doctor",
        "edad": 55,
        "especialidad": "Pediatría",
        "licencia": "MED-22334",
        "pacientes_atendidos": 980
    },

    "4.987.654-3": {
        "nombre": "Marcos",
        "apellido": "Polos",
        "usuario": "doctor",
        "edad": 48,
        "especialidad": "Neurología",
        "licencia": "MED-77881",
        "pacientes_atendidos": 760
    },

    "2.369.852-1": {
        "nombre": "Aquiles",
        "apellido": "Muero",
        "usuario": "doctor",
        "edad": 60,
        "especialidad": "Traumatología",
        "licencia": "MED-33445",
        "pacientes_atendidos": 1200
    },

    "9.147.258-6": {
        "nombre": "Isodro",
        "apellido": "Perro",
        "usuario": "doctor",
        "edad": 41,
        "especialidad": "Ginecología",
        "licencia": "MED-99887",
        "pacientes_atendidos": 540
    },

    "1.753.964-2": {
        "nombre": "Julio",
        "apellido": "Menta",
        "usuario": "doctor",
        "edad": 50,
        "especialidad": "Dermatología",
        "licencia": "MED-55664",
        "pacientes_atendidos": 630
    },

    #ADMINISTRADOR

    "6.666.666-6": {
        "nombre": "knn",
        "apellido": "knn",
        "usuario": "control",
        "edad": 66,
        "area": "Administrativa",
    },
}

#FUNCION PRNCIPAL, GESTION PERSONAL
def main():
    print(""""
===============================================          
= BIENVENIDO AL SISTEMA DE GESTIÓN PERSONAL!! =
===============================================
          """)
    #DATOS
    usuarios = USUARIOS_INICIALES.copy()
    pacientes = {}
    citas = []

    #REVISAR RUT
    rut = input("""
Porfavor, Ingrese su RUT, con punto y guion.
(ej: 19.876.465-8)

RUT:
                """)
    
    if rut in usuarios:
        usuario = usuarios[rut]
        print(f"""
Que rico verte!!, ♥{usuario['nombre']} {usuario['apellido']}♥! =

({usuario['usuario']})
              """)
       
    
    #TIPO USUARIO POR USUARIO
        if usuario["usuario"].lower() == "doctor":
            menu.menu_doctor(usuarios, pacientes, citas, rut)
        elif usuario["usuario"].lower() == "paciente":
            menu.menu_paciente(usuarios, citas, rut)
        else:
            menu.menu_administrador(usuarios, pacientes, citas)
    #REGISTRO SI NO SE ENCUENTRA EL RUT 
    else:
        print("Usuario no encontrado!!.")
        print()
        print("""
        Eres nuevo?...

        Deseas registrarte como nuevo paciente?
        (s/n): """)
        if input().lower() =="s":
            gestion.registrar_nuevo_paciente(usuario, pacientes)
    print("""
    =======================================================
    = Gracias por usar el sistema de Gestionde Pacientes! =        
    =======================================================
            """)
    
#SI ESTE ARCHIVO SE EJECUTA DIRECTAMENTE (NO IMPORTADO), ENTONCES SE EJECUTA ENTERO
if __name__ == "__main__":
    main()