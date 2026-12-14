"""  
Programa en la terminal para administrar la cartelera de un cine. Permite agregar un nuevo registro de peliculas, modificar los registro existentes, buscar por ID, eliminar un registro y mostrar un resumen de las peliculas registradas.
"""

# Lista para las peliculas y variable para el menu
cartelera = []
opcion = 0

# Funcion para agregar pelicula a la lista

def agregar_pelicula(cartelera, titulo, genero, director, duracion):  
    """
    Crea un ID que va incrementando de 1 a 1 para la pelicula.

    Agrega los datos al diccionario y los guarda en la lista de cartelera.

    Devuelve la pelicula agregada.

    """
    # Condicionales para agregar ID automatico
    if len(cartelera) == 0:
        id_pelicula = 1
    else:
        id_pelicula = cartelera[-1]["id"] + 1

    pelicula = {
        "id": id_pelicula,
        "titulo": titulo,
        "genero": genero,
        "director": director,
        "duracion": duracion
    }

    cartelera.append(pelicula)

    return pelicula


# Funcion para buscar la pelicula por el ID

def buscar_pelicula(cartelera, id_pelicula):
    """
    Buscar la pelicula por el ID ingresado

    Si lo encuentra devuelve el dato, caso contrario devulve None
    """
    for p in cartelera:
        if p["id"] == id_pelicula:
            return p
    return None


# Funcion para modificar la pelicula

def modificar_pelicula(cartelera, id_pelicula, titulo, genero, director, duracion):
    """
    Cambia los datos de la pelicula seleccionada por ID

    Devuelve la pelicula con los nuevos datos o si no existe devulve None
    """

    pelicula = buscar_pelicula(cartelera, id_pelicula)

    if pelicula == None:
        return None

    pelicula["titulo"] = titulo
    pelicula["genero"] = genero
    pelicula["director"] = director
    pelicula["duracion"] = duracion

    return pelicula


# Funcion para eliminar pelicula

def eliminar_pelicula(cartelera, id_pelicula):
    """
    Elimina una pelicula por su ID
    
    Devuelve la pelicula que se elimino, si no esta devuelve None
    """
    pelicula = buscar_pelicula(cartelera, id_pelicula)

    if pelicula == None:
        return None

    cartelera.remove(pelicula)
    return pelicula

# Funcion para mostrar un resumen

def mostrar_resumen(cartelera):
    """
    Se muestra un diccionario con cantidad de peliculas, total de minutos y promedio de duracion
    """
    cantidad_peliculas = len(cartelera)
    total_duracion = 0

    for p in cartelera:
        total_duracion = total_duracion + p["duracion"]

    if cantidad_peliculas > 0:
        promedio = total_duracion / cantidad_peliculas
    else:
        promedio = 0

    return {"cantidad": cantidad_peliculas, "total": total_duracion, "promedio": promedio}



# Ciclo while para el menu
while opcion != 6:
    print("======Menu de Opciones======")
    print("1.Agregar nueva pelicula")
    print("2.Modificar datos")
    print("3.Buscar pelicula")
    print("4.Eliminar pelicula")
    print("5.Mostrar resumen")
    print("6.Salir")
    opcion = int(input("Eliga una opcion: "))

    match opcion:
        case 1:

            print()
            print("Ingrese los datos requeridos")
            titulo = input("Titulo: ")
            genero = input("Genero: ")
            director = input("Director: ")
            duracion = input("Duracion (minutos): ")

            if duracion.isdigit() == False:
                print("La duracion debe ser un numero entero positivo")
            else:
                nueva_pelicula = agregar_pelicula(cartelera, titulo, genero, director, int(duracion))
                print(f"Pelicula Agregada: {nueva_pelicula["titulo"]} - {nueva_pelicula["id"]}")
                print()

        case 2:

            print()
            # Validar si la lista tiene elementos o si esta vacia
            if len(cartelera) == 0:
                print("No hay peliculas registradas")
                continue

            entrada = input("Ingrese el ID de la pelicula a modificar: ")
            if entrada.isdigit() == False:
                print("El ID debe ser un numero")
                print()
                continue

            id_pelicula = int(entrada)
            pelicula_modificada = buscar_pelicula(cartelera, id_pelicula)

            if pelicula_modificada == None:
                print("El ID ingresado no existe")
            else:
                print("Deja vacio (Enter) lo que no desee cambiar")
                nuevo_titulo = input(f"Titulo [{pelicula_modificada['titulo']}]: ")
                nuevo_genero = input(f"Genero [{pelicula_modificada['genero']}]: ")
                nuevo_director = input(f"Director [{pelicula_modificada['director']}]: ")
                nueva_duracion = input(f"Duracion [{pelicula_modificada['duracion']}]: ")

                # Si no se ingreso un valor se deja el dato que ya tenia
                if nuevo_titulo == "":
                    nuevo_titulo = pelicula_modificada["titulo"]
                if nuevo_genero == "":
                    nuevo_genero = pelicula_modificada["genero"]
                if nuevo_director == "":
                    nuevo_director = pelicula_modificada["director"]
                if nueva_duracion == "":
                    nueva_duracion = str(pelicula_modificada["duracion"])

                if nueva_duracion.isdigit():
                    pelicula_actual = modificar_pelicula(cartelera, id_pelicula, nuevo_titulo,nuevo_genero, nuevo_director, int(nueva_duracion))
                    print(f"Pelicula modificada: {pelicula_actual['titulo']} - ID {pelicula_actual['id']}")
                else:
                    print("La duracion debe ser un numero. No se modifico la pelicula")
                print()


        case 3:

            print()
            # Validar si la lista tiene elementos o si esta vacia
            if len(cartelera) == 0:
                print("No hay peliculas registradas")
                continue
            
            entrada = input("Ingrese el numero de ID: ")
            if not entrada.isdigit():
                print("El ID debe ser un numero")
                print()
                continue

            id_pelicula = int(entrada)
            pelicula_encontrada = buscar_pelicula(cartelera, id_pelicula)

            if pelicula_encontrada == None:
                print("El ID ingresado no existe")
            else:
                print("====Datos Encontrados====")
                print(f"ID: {pelicula_encontrada['id']}")
                print(f"Titulo: {pelicula_encontrada['titulo']}")
                print(f"Genero {pelicula_encontrada['genero']}")
                print(f"Director: {pelicula_encontrada['director']}")
                print(f"Duracion: {pelicula_encontrada['duracion']} min")
                print()

        case 4:

            print()
            # Validar si la lista tiene elementos o si esta vacia
            if len(cartelera) == 0:
                print("No hay peliculas registradas")
                print()
                continue

            entrada = input("Digite el ID de la pelicula a eliminar: ")
            if not entrada.isdigit():
                print("El ID debe ser un numero")
                print()
                continue

            id_pelicula = int(entrada)
            pelicula_eliminada = eliminar_pelicula(cartelera, id_pelicula)

            if pelicula_eliminada == None:
                print("El ID ingresado no existe")
            else:
                print(f"Pelicula eliminada: {pelicula_eliminada['titulo']}")
            print()

        case 5:

            print()
            # Validar si la lista tiene elementos o si esta vacia
            if len(cartelera) == 0:
                print("No hay peliculas registradas")
                print()
                continue

            resumen = mostrar_resumen(cartelera)

            print("====== Peliculas en cartelera ======")
            print(f"{'ID':<5}{'Titulo':<20}{'Genero':<15}{'Director':<20}{'Duracion':<10}")
            print("-" * 77)
            for p in cartelera:
                print(f"{p['id']:<5}{p['titulo']:<20}{p['genero']:<15}{p['director']:<20}{p['duracion']:<10}")
            print("-" * 77)
            print()

            print("====== Resumen ======")
            print(f"Cantidad de peliculas: {resumen['cantidad']}")
            print(f"Total de minutos: {resumen['total']}")
            print(f"Duracion promedio: {resumen['promedio']:.1f} minutos")
            print()

        case 6:

            print()
            print("Saliendo del sistema...¡Adios!")

        case _:

            print()
            print("Error...opcion no valida")
            print()
