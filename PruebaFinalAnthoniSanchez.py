juegos = {}
"""
clave a usar: codigo
valores a usar: titulo, plataforma, genero, clasificacion y multijugador
"""
inventario = {}
"""
clave a usar: codigo
valores a usar: precio y stock
"""

#devuelve FALSE si no hay nombre
def validar_nombre(nombre):
    return nombre.strip() != ""
#listo

#verifica la opcion seleccionada y retorna el numero que cumple las condiciones
def leer_opcion():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
    opcion = 0
    try:
        opcion = int(input("Ingrese opcion:\n"))
    except ValueError:
        print("Ingrese un numero entero")

    if 0 <= opcion <= 6:
        return opcion
    else:
        print("Debe seleccionar una opción válida")
        return 
#listo

#Recibe la plataforma como parámetro, no retorna ningún valor y muestra el resultado directamente por pantalla.
#OPCION 1
def stock_plataforma():
    total=0
    plataforma = input("Ingrese plataforma a consultar:\n")
    plataforma.strip()
    plataforma.lower()

    if validar_nombre(plataforma) == False:
        print("No deje la casilla vacia")
        return

    for codigo in juegos:
        if juegos[codigo[plataforma]]:
            total += 1
        else:
            pass

    print(f"El total de stock disponibles es: {total}")
#listo

#OPCION 2
#Recibe el precio mínimo y máximo como parámetros (estos valores deben ser mayores o iguales a cero y el p_min menor o igual al p_max), no retorna ningún valor y muestra los resultados directamente por pantalla.
def busqueda_precio(p_min, p_max):
    if p_max <= p_min:
        print("El maximo tiene que ser mayor que el minimo")
        return
    
    for codigo in juegos:
        if p_min <= juegos[codigo[7]] <= p_max:
            resultados = [juegos[codigo[1]], juegos[codigo()]]
            
#cosa
#Recorre el diccionario y retorne True si el código existe, o False si no existe.
def buscar_codigo(codigo_a_buscar):
    for codigo in juegos:
        if juegos[codigo[codigo_a_buscar]]:
            return True
        else:
            return False

#OPCION 3
def actualizar_precio(codigo, nuevo_precio):
    if nuevo_precio <= 0:
        print("Use un numero entero mayor a cero")
    for codigo in juegos:
        if juegos[codigo[codigo]]:
            juegos[codigo[7]] = nuevo_precio

#OPCION 4
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):

    if validar_nombre(codigo or titulo or genero or plataforma or editor) == False:
        print("No deje vacia el/los parametros")
        return
    
    if validar_nombre(clasificacion.upper()) == False:
        print("No deje vacia el/los parametros")
    elif clasificacion != "E" or "T" or "M":
        print("Solo se aceptan clasificaciones 'E', 'T' o 'M'")
        return
    
    if precio or stock <= 0:
        print("Use un numero entero mayor o igual a cero")
        return

    juego_nuevo = {"codigo": codigo [titulo, plataforma, genero, clasificacion.upper(), multiplayer, editor, precio, stock]
             }
    juegos.append(juego_nuevo)
    print("Juego agregado")
    return

#OPCION 5
def eliminar_juego(codigo):
    for codigo in juegos:
        if juegos[codigo()]:
            juegos.clear[codigo]
            return
        
    


while True:
    opcion = leer_opcion()
    if opcion == 1:
        stock_plataforma()
    elif opcion == 2:
        min = int(input("Ingrese precio mínimo:\n"))
        max = int(input("Ingrese precio máximo:\n"))
        busqueda_precio(min, max)
    elif opcion == 3:
        codimi = input("Ingrese código del juego:")
        actualizar_precio(codimi)
    elif opcion == 4:
        codigo = input("Ingrese codigo del juego: ")
        titulo = input("Ingrese titulo: ")
        plataforma = input("Ingrese plataforma: ")
        genero = input("Ingrese genero: ")
        clasificacion = input("Ingrese clasificacion: ")
        multiplayer = input("¿Es multiplayer? (s/n): ")
        editor = input("Ingrese editor: ")
        precio = int(input("Ingrese precio: "))
        stock = int(input("Ingrese codigo del juego: "))
        agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock)
    elif opcion == 5:
        eliminar_juego()
    elif opcion == 6:
        print("Programa finalizado")
        break


