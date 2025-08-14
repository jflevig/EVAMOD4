from Clases import Libro

def guardar_datos(biblioteca):
    try:
        with open("biblioteca.txt", "w") as documento:
            for libro in biblioteca.lista_libros:
                documento.write(f'{libro.titulo},{libro.autor},{libro.anio_publicacion},{libro.get_estado()}\n')

    except FileNotFoundError:
        print("Archivo no existe.")
    except IOError:
        print("No se puede leer/escribir el archivo")

def cargar_datos(biblioteca):
    try:
        with open("biblioteca.txt", "r") as documento:
            lineas = documento.readlines()
            for linea in lineas:
                datos = linea.strip().split(",")
                titulo = datos[0]
                autor = datos[1]
                anio_publicacion = datos[2]
                estado = datos[3]
                libro = Libro(titulo,autor, anio_publicacion)
                libro.set_estado(estado)
                biblioteca.lista_libros.append(libro)

    except FileNotFoundError:
        print("Archivo no existe.")
    except IOError:
        print("No se puede leer/escribir el archivo")