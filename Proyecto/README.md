====================================
= Sistema de Gestión Centro Medico =
====================================


============================
= Tabla de Contenidos:     =
============================
= Descripción              =
= Características          =
= Estructura del Proyecto  =
= Instalación y Uso        =
= Tipos de Usuarios        =
= Flujo del Sistema        =
= Módulos del Sistema      =
= Estructura de Datos      =
= Ejemplos de Uso          =
= Diagramas                =
= Tecnologías              =
= Autor                    = 
= Licencia                 =
============================


================
= Descripción: =
=======================================================================================================================================================
= Sistema de gestión desarrollado en Python para el trabajo final Módulo 3 del programa Full Stack Python Trainee.                                    =
= Permite la gestión integral de pacientes, doctores y administradores con diferentes niveles de acceso y funcionalidades específicas para cada rol.  =
=======================================================================================================================================================


=======================
= Objetivo Principal: =
==============================================================================================================================================
= Gestionar eficientemente la información médica, citas y registros en un entorno hospitalario mediante una interfaz de terminal intuitiva.  =
==============================================================================================================================================


====================
= Características: =
====================
==================
= Para Pacientes =
========================================
= - Ver información personal completa  =
= - Consultar historial médico         =
= - Visualizar citas programadas       =
= - Solicitar nuevas citas             =
= - Ver medicamentos recetados         =
= - Actualizar datos personales        =
========================================
=================
= Para Doctores =
=================================
= - Listar pacientes asignados  =
= - Agendar nuevas citas        =
= - Ver citas del día           =
= - Agregar notas al historial  =
= - Buscar pacientes por RUT    =
= - Recetar medicamentos        =
= - Ver estadísticas médicas    =
=================================
========================
= Para Administradores =
====================================
= - Registrar nuevos doctores      =
= - Listar todos los usuarios      =
= - Ver todas las citas            =
= - Generar reportes estadísticos  =
= - Buscar usuarios                =
= - Exportar datos del sistema     =
====================================


================================
= Validaciones Implementadas:  =
===========================================
= - Validación de RUT (formato chileno)   =
= - Clasificación etaria automática       =
= - Validación de prioridades de citas    =
= - Control de alergias vs medicamentos   =
= - Validación de especialidades médicas  =
= - Verificación de datos de entrada      =
===========================================


============================
= Estructura del Proyecto  =
==========================================================================
=   proyecto/                                                            =
=   │                                                                    =
=   ├── main.py                    # Punto de entrada principal          =
=   ├── README.md                  # Documentación (este archivo)        =
=   └── modulos/                                                         =
=       ├── __init__.py           # Inicializador del paquete            =
=       ├── datos_basicos.py      # Funciones de captura de datos        =
=       ├── validaciones.py       # Validaciones y lógica condicional    =
=       ├── menu.py               # Sistema de menús por usuario         =
=       ├── gestion_datos.py      # Gestión de estructuras de datos      =
=       └── funciones_utiles.py   # Funciones auxiliares                 =
==========================================================================


=============================
= Descripción de Archivos:  =
===========================================================================================================================================
= ARCHIVO              =  DESCRIPCION                   =  FUNCIONES PRINCIPALES                                                          =
===========================================================================================================================================
= main.py              =  Punto de entrada del sistema  =  main(), datos iniciales, autenticación                                         =
===========================================================================================================================================
= datos_basicos.py     =  Captura de datos de usuarios  =  capturar_datos_paciente(), capturar_datos_cita()                               =
===========================================================================================================================================
= validaciones.py      =  Validaciones del sistema      =  validar_rut(), clasificar_edad(), puede_recetar_medicamento()                  =
===========================================================================================================================================
= menu.py              =  Menús interactivos            =  menu_doctor(), menu_paciente(), menu_administrador()                           =
===========================================================================================================================================
= gestion_datos.py     =  Operaciones CRUD              =  registrar_nuevo_paciente(), listar_pacientes_doctor(), estadisticas_doctor()   =
===========================================================================================================================================
= funciones_utiles.py  =  Utilidades generales          =  limpiar_pantalla(), calcular_imc(), validar_email()                            =
===========================================================================================================================================


=====================
= Instalación y Uso =
=====================
=======================
= Requisitos Previos: =
================================================
= - Python 3.8 o superior                      =
= - Terminal/Consola compatible                =
= - Sistema operativo: Windows, Linux o macOS  =
================================================


========================
= Pasos de Instalación =
========================
=================================
= Clonar/Descargar el proyecto  =
=============================================================================
=    (bash)                                                                 =
=                                                                           =
=    git clone https://github.com/k6n6n6/-Proyecto-M-dulo-3-_-ABP.git       =
=    cd sistema_gestion                                                     =
=                                                                           =
=============================================================================
====================================
= Verificar instalación de Python  =
===============================================
=    (bash)                                   =
=                                             =
=    python --version                         =
=    # Debe mostrar: Python 3.8.x o superior  =
=                                             =
===============================================
========================
= Ejecutar el sistema  =
========================
=    (bash)            =
=                      =
=    python main.py    =
=                      =
========================


===================
= Datos de Prueba =
===================
==============================================================
= El sistema incluye usuarios pre-registrados para pruebas:  =
= ============================================================
===============================
= Pacientes (RUTs de prueba)  =
================================================
= - "16.589.874-5": Susa Nita (45 años, O+)    =
= - "12.345.678-9": Alma Clara (30 años, A+)   =
= - "11.223.344-5": Lola Mento (40 años, AB+)  =
================================================
==============================
= Doctores (RUTs de prueba)  =
==============================================
= - "6.975.097-4": Don Papi (Cardiología)    =
= - "3.258.741-9": Celio Fonio (Pediatría)   =
= - "4.987.654-3": Marcos Polo (Neurología)  =
==============================================
=============================
= Administrador (RUT único) =
=======================================
= - "6.666.666-6": knn knn (Control)  =
=======================================


======================
= Tipos de Usuarios  =
======================
=========================
= Comparativa de Roles  =
===============================================================================================================
=  CARACTERISTICA     =  PACIENTE               =  DOCTOR                      =  ADMINISTRADOR               =
===============================================================================================================
=  ACCESO             =  Información personal   =  Panel médico                =  Control total               =
===============================================================================================================
=  FUNCIONES          =  Ver datos, citas       =  Gestión pacientes, recetas  =  Gestión usuarios, reportes  =
===============================================================================================================
=  DATOS ESPECIFICOS  =  Tipo sangre, alergias  =  Especialidad, licencia      =  Área administrativa         =
===============================================================================================================
=  MENU DISPONIBLE    =  7 opciones             =  8 opciones                  =  7 opciones                  =
===============================================================================================================


================================
= Ejemplo de Datos de Usuario  =
==================================================================================
=    (python)                                                                    =
=                                                                                =
=    # Estructura de paciente                                                    =
=    {                                                                           =
=        "16.589.874-5": {                                                       =
=            "nombre": "Susa",                                                   =
=            "apellido": "Nita",                                                 =
=            "usuario": "paciente",                                              =
=            "edad": 45,                                                         =
=            "tipo_sangre": "O+",                                                =
=            "alergias": ["penicilina"],                                         =
=            "historial": ["Consulta general 2023", "Control presión 2024"]      =
=        }                                                                       =
=    }                                                                           =
=                                                                                =
=                                                                                =
=    # Estructura de doctor                                                      =
=    {                                                                           =
=        "6.975.097-4": {                                                        =
=            "nombre": "Don",                                                    =
=            "apellido": "Papi",                                                 =
=            "usuario": "doctor",                                                =
=            "edad": 74,                                                         =
=            "especialidad": "Cardiología",                                      =
=            "licencia": "MED-12345",                                            =
=            "pacientes_atendidos": 1500                                         =
=        }                                                                       =
=    }                                                                           =
=                                                                                =
==================================================================================


======================
= Flujo del Sistema  =
======================
================================
= Diagrama de Flujo Principal  =
===========================================================
=    (graph TD)                                           =
=                                                         =
=        A[Inicio del Sistema] --> B[Ingreso de RUT]      =
=        B --> C{¿RUT válido?}                            =
=        C -->|Sí| D[Identificar tipo de usuario]         =
=        C -->|No| E[Ofrecer registro como paciente]      =
=                                                         =
=        D --> F{Paciente?}                               =
=        F -->|Sí| G[Mostrar Menú Paciente]               =
=        F -->|No| H{Doctor?}                             =
=        H -->|Sí| I[Mostrar Menú Doctor]                 =
=        H -->|No| J[Mostrar Menú Administrador]          =
=                                                         =
=        E --> K{¿Registrarse?}                           =
=        K -->|Sí| L[Capturar datos del paciente]         =
=        K -->|No| M[Mostrar mensaje despedida]           =
=                                                         =
=        G --> N[Operaciones específicas]                 =
=        I --> N                                          =
=        J --> N                                          =
=        L --> N                                          =
=                                                         =
=        N --> O[¿Cerrar sesión?]                         =
=        O -->|Sí| P[Fin del programa]                    =
=        O -->|No| N                                      =
=                                                         =
===========================================================


=============================
= Proceso de Autenticación  =
================================================================================
= - Ingreso de RUT: El usuario ingresa su RUT con formato XX.XXX.XXX-X         =
= - Validación: Sistema verifica existencia en USUARIOS_INICIALES              =
= - Identificación: Determina tipo de usuario (paciente/doctor/administrador)  =
= - Redirección: Muestra menú específico según rol                             =
= - Registro: Si RUT no existe, ofrece registro como nuevo paciente            =
================================================================================


========================
= Módulos del Sistema  =
========================
============
= main.py  =
=========================================================================
=    (python)                                                           =
=                                                                       =
=    # Función principal qangular para todo el sistema                   =
=    def main():                                                        =
=        # Inicialización de datos                                      =
=        usuarios = USUARIOS_INICIALES.copy()                           =
=        pacientes = {}                                                 =
=        citas = []                                                     =
=                                                                       =
=        # Autenticación                                                =
=        rut = input("Ingrese su RUT: ")                                =
=                                                                       =
=       if rut in usuarios:                                             =
=            usuario = usuarios[rut]                                    =
=            # Redirigir según tipo de usuario                          =
=            if usuario["usuario"].lower() == "doctor":                 =
=                menu.menu_doctor(usuarios, pacientes, citas, rut)      =
=            # ... resto de la lógica                                   =
=                                                                       =
=========================================================================
= Responsabilidades:  =
=============================================
= - Punto de entrada del programa           =
= - Inicialización de estructuras de datos  =
= - Autenticación de usuarios               =
= - Redirección a menús específicos         =
=============================================
=============================
= modulos/datos_basicos.py  =
=================================================================================
=    (python)                                                                   =
=                                                                               =
=    def capturar_datos_paciente():                                             =
=        """Captura y valida datos de nuevo paciente"""                         =
=        print("=== REGISTRO DE NUEVO PACIENTE ===")                            =
=        rut = input("RUT (ej: 12.345.678-9): ").strip()                        =
=        # ... captura de nombre, edad, tipo sangre, alergias                   =
=                                                                               =
=        return {                                                               =
=            "rut": rut,                                                        =
=            "nombre": nombre,                                                  =
=            # ... resto de campos                                              =
=            "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M:%S")     =
=        }                                                                      =
=                                                                               =
=================================================================================
= Funciones clave:  =
================================================================
= - capturar_datos_paciente(): Registro completo de pacientes  =
= - capturar_datos_cita(): Creación de nuevas citas médicas    =
================================================================
============================
= modulos/validaciones.py  =
=============================================================
=    (python)                                               =
=                                                           =
=    def clasificar_edad(edad):                             =
=        """Clasifica pacientes según rangos etarios"""     =
=        if edad < 1:                                       =
=            return "Lactante"                              =
=        elif 1 <= edad < 13:                               =
=            return "Niño/a"                                =
=        # ... resto de clasificaciones                     =
=        else:                                              =
=            return "Tercera edad"                          =
=                                                           =
=============================================================
= Validaciones implementadas:  =
============================================
= - RUT válido                             =
= - Rangos de edad médicos                 =
= - Prioridades de citas                   =
= - Compatibilidad alergias-medicamentos   =
= - Restricciones por especialidad médica  =
============================================
====================
= modulos/menu.py  =
===================================================================
=    (python)                                                     =
=                                                                 =
=    def menu_doctor(usuarios, pacientes, citas, rut_doctor):     =
=        """Menú interactivo para doctores"""                     =
=        while True:                                              = 
=            print("""                                            =
=            === PANEL DOCTOR ===                                 =
=            1. Ver mis pacientes                                 =
=            2. Agendar nueva cita                                =
=            # ... 8 opciones totales                             =
=            """)                                                 =
=            opcion = input("Seleccione opción: ")                =
=            # ... lógica de cada opción                          =
=                                                                 =
===================================================================
= Menús disponibles:  =
========================================================
= - menu_doctor(): 8 opciones para gestión médica      =
= - menu_paciente(): 7 opciones para autoconsulta      =
= - menu_administrador(): 7 opciones para supervisión  =
========================================================
=============================
= modulos/gestion_datos.py  =
=============================================================
=    (python)                                               =
=                                                           =
=    def registrar_nuevo_paciente(usuarios, pacientes):     =
=        """Registra paciente en ambas estructuras"""       =
=        datos = capturar_datos_paciente()                  =
=        rut = datos['rut']                                 =
=                                                           =
=        if rut in usuarios:                                =
=            print("RUT ya registrado")                     =
=        return False                                       =
=                                                           =
=        # Agregar a usuarios                               =
=        usuarios[rut] = {                                  = 
=            "nombre": datos['nombre'],                     =
=            # ... datos básicos                            =
=        }                                                  =
=                                                           =
=        # Agregar a pacientes (con más detalles)           =
=        pacientes[rut] = datos                             =
=        return True                                        =
=                                                           =
=============================================================
= Operaciones principales:  =
===================================
= - CRUD de pacientes y doctores  =
= - Gestión de historial médico   =
= - Administración de citas       =
= - Control de medicamentos       =
= - Estadísticas médicas          =
===================================
===============================
= modulos/funciones_utiles.py =
====================================================
=    (python)                                      =
=                                                  =
=    def calcular_imc(peso, altura):               =
=        """Calcula Índice de Masa Corporal"""     =
=        if altura <= 0:                           =
=            return None                           =
=                                                  =
=        imc = peso / (altura ** 2)                =
=                                                  =
=        if imc < 18.5:                            =
=            clasificacion = "Bajo peso"           =
=        # ... clasificaciones IMC                 =
=                                                  =
=        return {                                  =
=            "imc": round(imc, 2),                 =
=            "clasificacion": clasificacion        =
=        }                                         =
=                                                  =
====================================================
= Funciones auxiliares: =
==============================================================
= - limpiar_pantalla(): Limpieza de consola multiplataforma  =
= - calcular_imc(): Cálculo de índice de masa corporal       =
= - validar_email(): Validación básica de correo             =
= - Funciones recursivas para búsquedas                      =
==============================================================


========================
= Estructura de Datos  =
========================
=============================
= Diccionarios Principales  =
===========================================================================
=    (python)                                                             =
=                                                                         =
=    # Estructura USUARIOS_INICIALES                                      =
=    USUARIOS_INICIALES = {                                               =
=        "RUT": {                                                         =
=            "nombre": str,                                               =
=            "apellido": str,                                             =
=            "usuario": str,  # "paciente", "doctor", "control"           =
=            "edad": int,                                                 =
=            # Campos específicos por tipo...                             =
=        }                                                                =
=    }                                                                    =
=                                                                         =
=    # Estructura de PACIENTES (más detallada)                            =
=    pacientes = {                                                        =
=        "RUT": {                                                         =
=            "rut": str,                                                  =
=            "nombre": str,                                               =
=            "apellido": str,                                             =
=            "edad": int,                                                 =
=            "tipo_sangre": str,  # "O+", "A-", etc.                      =
=            "alergias": list,    # ["penicilina", "polen"]               =
=            "historial": list,   # ["Consulta 2023", "Control 2024"]     =
=            "fecha_registro": str,                                       =
=            "activo": bool,                                              =
=            "medicamentos": list  # [{medicamento, dosis, fecha}]        =
=        }                                                                =
=    }                                                                    =
=                                                                         =
=    # Estructura de CITAS                                                =
=    citas = [                                                            =
=        {                                                                =
=            "id": str,                                                   =
=            "rut_paciente": str,                                         =
=            "fecha": str,        # "DD/MM/AAAA"                          =
=            "hora": str,         # "HH:MM"                               =
=            "motivo": str,                                               =
=            "prioridad": str,    # "Alta/Media/Baja"                     =
=            "estado": str        # "Programada/Completada/Cancelada"     =
=        }                                                                =
=    ]                                                                    =
=                                                                         =
===========================================================================
==========================
= Validaciones de Datos  =
=============================================================================
=    (python)                                                               =
=                                                                           =
=    # Ejemplo: Validación de tipo de sangre                                =
=    tipos_validos = ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']     =
=                                                                           =
=    # Ejemplo: Clasificación etaria                                        =
=    CATEGORIAS_ETARIAS = {                                                 =
=        (0, 17): "Menor de edad",                                          =
=        (18, 35): "Adulto joven",                                          =
=        (36, 59): "Adulto",                                                =
=        (60, 74): "Adulto mayor",                                          =
=        (75, 150): "Tercera edad"                                          =
=    }                                                                      =
=                                                                           =
=============================================================================


====================
= Ejemplos de Uso  =
====================
====================================
= Ejemplo 1: Registro como Doctor  =
==========================================================
=    text                                                =
=                                                        =
=    ===============================================     =
=    = BIENVENIDO AL SISTEMA DE GESTIÓN PERSONAL!! =     =
=    ===============================================     =
=                                                        =
=    Porfavor, Ingrese su RUT, con punto y guion.        =
=    (ej: 19.876.465-8)                                  =
=                                                        =
=    RUT: 6.975.097-4                                    =
=                                                        =
=    Que rico verte!!, ♥Don Papi♥! = (doctor)            =
=                                                        =
=    ================                                    =
=    = PANEL DOCTOR =                                    =
=    ================                                    =
=    Dr. Papi:                                           =
=                                                        =
=    1. Ver mis pacientes                                =
=    2. Agendar nueva cita                               =
=    3. Ver citas del día                                =
=    4. Agregar nota al historial                        =
=    5. Buscar paciente por RUT                          =
=    6. Recetar medicamento                              =
=    7. Ver estadísticas                                 =
=    8. Cerrar sesión                                    =
=                                                        =
=    Favor ingresar opción (1-8): 1                      =
=                                                        =
==========================================================
====================================
= Ejemplo 2: Búsqueda de Paciente  =
=================================================
=    (python)                                   =
=                                               =
=    # Desde el menú del doctor, opción 5       =
=    Ingrese RUT del paciente: 16.589.874-5     =
=                                               =
=    ============================               =
=    = INFORMACIÓN DEL PACIENTE =               =
=    ============================               =
=                                               =
=    Nombre: Susa Nita                          =
=    Edad: 45 años                              =
=    Tipo de sangre: O+                         =
=    Alergias: penicilina                       =
=    Clasificación: Adulto                      =
=                                               =
=    ===============================            =
=    = HISTORIAL CLÍNICO COMPLETO: =            =
=    ===============================            =
=     1. Consulta general 2023                  =
=     2. Control presión 2024                   =
=    Total: 2 registros                         =
=                                               =
=================================================
======================================
= Ejemplo 3: Registro de Nueva Cita  =
=====================================================
=    (python)                                       =
=                                                   =
=    # Función capturar_datos_cita()                =
=    ======================                         =
=    = AGENDAR NUEVA CITA =                         =
=    ======================                         =
=                                                   =
=    RUT del paciente: 12.345.678-9                 =
=    Fecha (DD/MM/AAAA): 15/03/2024                 =
=    Hora (HH:MM): 10:30                            =
=    Motivo de la cita: Control rutinario           =
=    Prioridad (Alta/Media/Baja): Media             =
=                                                   =
=    # Resultado:                                   =
=    Cita agendada exitosamente para Alma Clara     =
=                                                   =
=====================================================


==============
= Diagramas  =
====================================
= Diagrama de Clases (Conceptual)  =
=========================================
=  classDiagram                         =
=      class Usuario {                  =
=          +String rut                  =
=          +String nombre               =
=          +String apellido             =
=          +String usuario              =
=          +int edad                    =
=          +mostrar_info()              =
=    }                                  =
=                                       =
=      class Paciente {                 =
=          +String tipo_sangre          =
=          +List alergias               =
=          +List historial              =
=          +String fecha_registro       =
=          +bool activo                 =
=          +ver_historial()             =
=          +solicitar_cita()            =
=      }                                =
=                                       =
=      class Doctor {                   =
=          +String especialidad         =
=          +String licencia             =
=          +int pacientes_atendidos     =
=          +recetar_medicamento()       =
=          +agregar_nota_historial()    =
=          +ver_estadisticas()          =
=      }                                =
=                                       =
=      class Administrador {            =
=          +String area                 =
=          +registrar_doctor()          =
=          +generar_reporte()           =
=          +exportar_datos()            =
=      }                                =
=                                       =
=      class Cita {                     =
=          +String id                   =
=          +String rut_paciente         =
=          +String fecha                =
=          +String hora                 =
=          +String motivo               =
=          +String prioridad            =
=          +String estado               =
=      }                                =
=                                       =
=      Usuario <|-- Paciente            =
=      Usuario <|-- Doctor              =
=      Usuario <|-- Administrador       =
=      Paciente "1" -- "*" Cita         =
=      Doctor "1" -- "*" Cita           =
=                                       =
=========================================
=================================================
= Diagrama de Secuencia - Registro de Paciente  =
======================================================
=  sequenceDiagram                                   =
=      participant U as Usuario                      =
=      participant M as main.py                      =
=      participant G as gestion_datos.py             =
=      participant D as datos_basicos.py             =
=      participant V as validaciones.py              =
=                                                    =
=      U->>M: Ingresa RUT no registrado              =
=      M->>U: Ofrece registro como paciente          =
=      U->>M: Confirma registro (s)                  =
=      M->>G: llama registrar_nuevo_paciente()       =
=      G->>D: llama capturar_datos_paciente()        =
=      D->>U: Solicita datos (nombre, edad, etc.)    =
=      U->>D: Proporciona datos                      =
=      D->>V: valida datos (edad, RUT)               =
=      V->>D: Datos válidos                          =
=      D->>G: Retorna diccionario con datos          =
=      G->>M: Confirma registro exitoso              =
=      M->>U: Muestra mensaje de bienvenida          =
=                                                    =
======================================================


================
= Tecnologías  =
================
==========================
= Lenguajes y Librerías  =
=================================================================
=  TECNOLOGIA  =  VERSION   =  USO EN EL PROYECTO               =
=================================================================
=  Python      =  3.8+      =  Lenguaje principal del sistema   =
=================================================================
=  datetime    =  Built-in  =  Manejo de fechas y horas         =
=================================================================
=  os          =  Built-in  =  Funciones del sistema operativo  =
=================================================================
=  json        =  Built-in  =  (Futura) Exportación de datos    =
=================================================================


=========================================
= Características de Python Utilizadas  =
======================================================================================================
=    (python)                                                                                        =
=                                                                                                    =
=    # 1. Diccionarios para estructuras de datos                                                     =
=    USUARIOS_INICIALES = {                                                                          =
=        "RUT": {"nombre": "valor", "edad": 30}                                                      =
=    }                                                                                               =
=                                                                                                    =
=    # 2. List comprehensions para procesamiento                                                     =
=    alergias_lista = [a.strip() for a in alergias.split(',')] if alergias else []                   =
=                                                                                                    =
=    # 3. Funciones recursivas                                                                       =
=    def buscar_rut_recursivo(usuarios, rut_buscar, index=0):                                        =
=        if index >= len(usuarios):                                                                  =
=            return None                                                                             =
=        # ... lógica recursiva                                                                      =
=                                                                                                    =
=    # 4. Manejo de excepciones                                                                      =
=    try:                                                                                            =
=        edad = int(input("Edad: "))                                                                 =
=    except ValueError:                                                                              =
=        print("Ingrese número válido")                                                              =
=                                                                                                    =
=    # 5. F-strings para formato                                                                     =
=    print(f"Dr. {doctor['apellido']} - Especialidad: {doctor.get('especialidad', 'General')}")      =
=                                                                                                    =
======================================================================================================


=====================================
= Patrones de Diseño Implementados  =
=============================================================================
= - Módularidad: Separación clara de responsabilidades                      =
= - Validación Centralizada: Módulo dedicado a validaciones                 =
= - Menús por Rol: Interfaz adaptada a cada tipo de usuario                 =
= - Inmutabilidad de Datos: Uso de .copy() para evitar efectos secundarios  =
=============================================================================


=========
= Autor =
==============================================
= Fabian Lucero                              =
=                                            =
= Contacto: [fabianlucero.693@gmail.com]     =
=                                            =
= Rol: Estudiante Full Stack Python Trainee  =
=                                            =
= Fecha del Proyecto: 22.01.2026             =
=                                            =
= Programa: Talento Digital - Módulo 3 ABP   =
==============================================




=====================
= Próximas Mejoras  =
=================================================
= Fase 2 - Persistencia de Datos                =
=    Implementar guardado en archivos JSON      =
=    Sistema de backup automático               =
=    Recuperación de datos después de cierre    =
=                                               =
= Fase 3 - Interfaz Mejorada                    =
=    Interfaz gráfica con Tkinter               =
=    Reportes en PDF                            =
=    Gráficos estadísticos                      =
=                                               =
= Fase 4 - Características Avanzadas            =
=    Sistema de turnos online                   =
=    Recordatorios por email/SMS                =
=    Integración con farmacia                   =
=    Historial médico digital completo          =
=================================================


*Sistema desarrollado con fines educativos para el programa Full Stack Python Trainee - Talento Digital 2026*