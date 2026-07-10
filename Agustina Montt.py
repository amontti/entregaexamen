def mostrarMenu():
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Cupos por tipo de plan")
        print("2. Búsqueda de planes por rango de precio")
        print("3. Actualizar precio de plan")
        print("4. Agregar plan")
        print("5. Eliminar plan")
        print("6. Salir")
        print("=====================================")

def seleccionarOpcion():
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if opcion <= 0 or opcion > 6:
                print("Debe seleccionar una opción válida")
            else:
                return opcion
        
        except ValueError:
            print("Debe seleccionar una opción válida")

def cupos_tipo(tipo, diccionarioPlanes, diccionarioInscripciones):
     
     tipo = tipo.strip().lower()
     cantidadCupos = 0

     for key, value in diccionarioPlanes.items():

          if tipo == value[1]:
               
               for keyInscripciones, valueInscripciones in diccionarioInscripciones.items():
                    if keyInscripciones == key:
                         cantidadCupos += valueInscripciones[1]
    
     print(f"la cantidad de cupos disponibles para el tipo {tipo} es {cantidadCupos}")     

def busqueda_precio(p_min, p_max, diccionarioPlanes, diccionarioInscripciones):
     
    listaPlanes = []

    for key, value in diccionarioPlanes.items():

        for claveInsc, valueInsc in diccionarioInscripciones.items():
      
            if claveInsc == key and valueInsc[0] >= p_min and valueInsc[0] <= p_max:

                nombreEnLista = (key, value[0])
                                                
                listaPlanes.append(nombreEnLista)
                listaPlanes.sort()
    
    for planes in listaPlanes:
        print(planes)
                                                
def buscar_codigo(codigo, diccionarioInscripciones):

    for codigoInsc in diccionarioInscripciones:

        if codigo == codigoInsc:
            return True
        else:
            return False
        
def actualizar_precio(codigo, nuevo_precio, diccionarioInscripciones):

    buscar_codigo(codigo, diccionarioInscripciones)

def validarCodigo(codigo):
 
    if codigo.strip() == "":
        return False
    else:
        return True

def validarNombre():

    if nombreValidar.strip() == "":
        return False
    else:
        return True
    
def validarTipo():
    
    tipoValidar = input("Ingrese el tipo del nuevo plan a agregar (mensual, trimestral, anual): ")

    if tipoValidar == "mensual" or tipoValidar == "trimestral" or tipoValidar == "anual":
        return True
    else:
        return False
    
def validarDuracion(): 

    duracionValidar = input("Ingrese la duración del nuevo plan a agregar: ")

    if duracionValidar > 0:
        return True
    else:
        return False
    
def validarAccesoPiscina():

    accesoPiscinaValidar = input("¿Incluye acceso a piscina? (s/n): ")
    if accesoPiscinaValidar == 'n':
        return False
    else:
        return True

def validarIncluyeClases():
    
    incluyeClasesValidar = input("¿Incluye clases grupales? (s/n): ")

    if incluyeClasesValidar == "n":
        return False
    else:
        return True
    
def validarHorario():

    horarioValidar = input("Ingrese el horario: ")

    if horarioValidar.strip() == "":
        return False
    else:
        return True
    
def validarPrecio():

    precioValidar = input("Ingrese el horario del nuevo plan a agregar")

    if precioValidar > 0:
        return True
    else:
        return False
    
def validarCupos():

    cuposValidar = input("Ingrese la cantidad de cupos: ")

    if cuposValidar >= 0:
        return True
    else:
        return False

# def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):


###################### codigo principal ##############################
planes = {
    'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
    'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
    'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
    'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
    'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
    'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

inscripciones = {
    'F001': [14990, 30],
    'F002': [22990, 10],
    'F003': [39990, 0],
    'F004': [35990, 6],
    'F005': [159990, 2],
    'F006': [18990, 15],
}

while True:
    mostrarMenu()
    opcionSeleccionada = seleccionarOpcion()

    if opcionSeleccionada == 1:

        tipoBuscar = input("Ingrese el tipo de plan según su duración a buscar: ") 
        
        cupos_tipo(tipoBuscar, planes, inscripciones)

    if opcionSeleccionada == 2:
         
         while True:                       
            try:               
                precioMinimo = int(input("Ingrese el minimo del precio: "))
                precioMaximo = int(input("Ingrese el máximo del precio: "))
                
                if precioMinimo and precioMinimo > 0:
                     break
                else:
                     print("Debe ingresar valores enteros")

            except ValueError:
                 print("Debe ingresar valores enteros")

         busqueda_precio(precioMinimo, precioMaximo, planes, inscripciones)
        
    if opcionSeleccionada == 3:

        codigoPlanCambiar = input("Ingrese el codigo del plan a modificar: ")
        precioNuevo = int(input("Ingrese el nuevo precio del plan: "))

        actualizar_precio(codigoPlanCambiar, precioNuevo, inscripciones)

    if opcionSeleccionada == 4:

         codigoValidar = input("Ingrese el codigo del nuevo plan a agregar: ")
         nombreValidar = input("Ingrese el nombre del nuevo plan a agregar: ")

    if opcionSeleccionada == 6:
        print("Programa finalizado.")
        break

         

