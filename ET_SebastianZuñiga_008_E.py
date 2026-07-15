diclibros = {'L001': ['Sombras del Sur', 'A. Rojas', 'novela', 2019, 'AndesPress', False],
             'L002': ['Python en Ruta', 'M. Diaz', 'tecnologia', 2023, 'Codebooks', True],
             'L003': ['Mar y Viento', 'C. Silva', 'poesia' ,2017, 'Litoral', False],
             'L004': ['Historia Breve', 'J. Perez', 'historia',2015 ,'Cronos', False],
             'L005': ['Mundos Lejanos', 'L. Torres', 'ciencia ficcion', 2021, 'Orion', True],
             'L006': ['Cocina Simple', 'R. Soto', 'cocina', 2018, 'Sabores', False]
                     }
dicprestamos = {'L001': [500,4],
                'L002': [700,0],
                'L003': [300,10],
                'L004': [400,2],
                'L005': [600,1],
                'L006': [350,6]
                }



def MostrarMenu():

    print("========== MENU PRINCIPAL ==========")
    print("1. Copias por Genero")
    print("2. Busqueda de libros por rango de multa")
    print("3. Actualizar multa de libro")
    print("4. Agregar Libro")
    print("5. Eliminar Libro")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese opcion del menu: "))
            if  1 <= opcion <= 6:
                return opcion
            else:
                print("opcion incorrecta,ingrese una opcion del menu")
        except ValueError:
            print("Ingrese solo numeros enteros")

def val_texto(texto):
    return texto != ""


def val_numero(numero):
    return numero >0

def novedad(novedad,diclibros):
    for clave in diclibros:
        if novedad == "s":
            diclibros[clave][5] == True
        elif novedad == "n":
            diclibros[clave][5] == False


def copias_genero(genero):  
    copias_disponibles = 0
    for clave in diclibros:
        if diclibros[clave][2] == genero:
            if clave in dicprestamos:
                copias_disponibles += dicprestamos[clave][1]
                
    print(f"El total de copias disponibles es: {copias_disponibles}")
                
def busqueda_multa(multa_min, multa_max,dicprestamos):
    for clave in dicprestamos:
        if (multa_min <= dicprestamos[clave][0] <= multa_max) and (dicprestamos[clave][1] >0):
            print(f"Los libros encontrados son: '{diclibros[clave][0]}'--'{clave}'")





def buscar_codigo(codigo,dicprestamos):
    for clave in dicprestamos:
        if dicprestamos[clave] == codigo:
            return True

def actualizar_multa(codigo,nueva_multa,dicprestamos):
    if buscar_codigo(codigo,dicprestamos):
        dicprestamos[codigo][0] = nueva_multa
        return True

def agregar_libro(codigo,titulo,autor,genero,anio,editorial,novedad,precio_multa,copias_disponibles):
    if codigo in diclibros:
        return False
    else:
        diclibros[codigo] = [titulo,autor,genero,anio,editorial,novedad]
        dicprestamos[codigo] = [multa,copias_disponibles]
        return True
    
def eliminar_libro(codigo):
    if buscar_codigo(codigo,dicprestamos):
        del diclibros[codigo]
        del dicprestamos[codigo]
        return True
    else:
        return False
    
while True:

    MostrarMenu()

    opc = leer_opcion()


    if opc == 1:
        genero = input("Ingrese el genero a buscar: ").lower()
        copias_genero(genero)
        
    elif opc == 2:
        while True:
            try:
                multa_min = int(input("Ingrese un valor minimo de multa a buscar: "))
                val_numero(multa_min)
                multa_max = int(input("Ingrese un valor maximo de multa a buscar: "))
                val_numero(multa_max)
                break
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_multa(multa_min, multa_max,dicprestamos)
                
    elif opc == 3:
        while True:
            codigo = input("Ingrese el codigo del libro: ").lower()
            while True:
                try:
                    nueva_multa = int(input("Ingrese nueva multa: "))
                    val_numero(nueva_multa)
                    break
                except ValueError:
                    print("Ingrese solo numeros")
            actualizar = actualizar_multa(codigo,nueva_multa,dicprestamos)
            if actualizar:
                print("Multa Actualizada")
            else:
                print("El codigo no existe")
                
            otra_multa = input("¿Desea actualizar otra multa(s/n)?")
            if otra_multa == "n":
                break
            
    elif opc == 4:
        while True:
            codigo = input("Ingrese codigo del libro: ").lower().strip()
            if val_texto(codigo):
                break
            else:
                print("No vacio ni espacios en blanco")

            
        while True:
            titulo = input("Ingrese titulo: ").lower().strip()
            if val_texto(titulo):
                break
            else:
                print("No vacio ni espacios en blanco")
            
        while True:
            autor  = input("Ingrese Autor: ").lower().strip()
            if val_texto(autor):
                break
            else:
                print("No vacio ni espacios en blanco")
            
        while True:
            genero = input("Ingrese genero: ").lower().strip()
            if val_texto(genero):
                break
            else:
                print("No vacio ni espacios en blanco")
        while True:
            try:
                anio = int(input("Ingrese año de publicacion: "))
                if val_numero(anio):
                    break
                else:
                    print("Numero entero mayor que cero")
                           
            except ValueError:
                print("Debe ingresar valores enteros")
                
        while True:
            editorial = input("Ingrese editorial: ").lower().strip()
            if val_texto(genero):
                break
            else:
                print("No vacio ni espacios en blanco")
                
        while True:
            es_novedad = input("¿Es novedad? (s/n): ").lower().strip()
            if es_novedad in ["s","n"]:
                novedad = novedad(novedad,diclibros)
                break
            else:
                print("solo ingresar 's' o 'n'")
            
        while True:
            try:
                multa = int(input("Ingrese precio de multa "))
                if val_numero(multa):
                    break
                else:
                    print("Numero entero mayor que cero")
                
            except ValueError:
                print("Debe ingresar valores enteros")
        
        while True:
            try:
                copias_disponibles = int(input("Ingrese copias disponibles"))
                if val_numero(copias_disponibles):
                    break
                else:
                    print("Numero entero mayor o igual que cero")
                
            except ValueError:
                print("Debe ingresar valores enteros")
                
        agregar = agregar_libro(codigo,titulo,autor,genero,anio,editorial,novedad,multa,copias_disponibles)

        if agregar:
            print("Libro Agregado")
        else:
            print("El libro ya existe")
        

    elif opc == 5:
        eliminar = input("Ingrese el codigo del libro a eliminar:  ").lower()

        if eliminar_libro(eliminar):
            print("Libro eliminado")
        else:
             print("El codigo no existe")
             
    elif opc == 6:
        print("Programa Finalizado")
        break
    
























    

    
