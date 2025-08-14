from Clases import *
from funciones import guardar_datos, cargar_datos


def mostrar_menu():
    print("-" * 65)
    print("Gestor de Biblioteca")
    print("-" * 65)

    print("1. Agregar Libro")
    print("2. Eliminar Libro")
    print("3. Ver todos los libros")
    print("4. Buscar Libro")
    print("5. Marcar Libro como prestado")
    print("6. Devolver libro")
    print("7. Salir")

    print("Elige una opción: ")

    print("-" * 65)

def menu_digital():
    print("-" * 65)

    print("1. Libro")
    print("2. Libro Digital")
    opcion = int(input("Elige una opción: "))

    print("-" * 65)
    formato = True
    if opcion == 1:
        return formato
    elif opcion == 2:
        formato = False
        return formato
    else:
        raise ValueError
        
    


def main():
    biblioteca = Biblioteca()
    cargar_datos(biblioteca)
    
    while True:
        mostrar_menu()
        try:
            opcion = int(input("¿Qué deseas hacer? "))

            if opcion == 1:
                try:
                    if menu_digital():
                        print("Ingresa datos del Libro:")
                        titulo = input("Título: ")
                        autor = input("Autor: ")
                        anio = input("Año de Publicación: ")
                        biblioteca.agregar_libro(Libro(titulo, autor, anio))
                    else:
                        print("Ingresa datos del Libro:")
                        titulo = input("Título: ")
                        autor = input("Autor: ")
                        anio = input("Año de Publicación: ")
                        formato = input("Formato: ")
                        biblioteca.agregar_libro(LibroDigital(titulo, autor, anio, formato))
            
                except ValueError:
                    print("Ingrese una opción válida")
                except TypeError:
                    print("Ingrese un número")

            elif opcion == 2:
                titulo = input("Ingrese el nombre del libro que desea eliminar: ")
                biblioteca.eliminar_libro(titulo)
            
            elif opcion == 3:
                biblioteca.listar_libros()

            elif opcion == 4:
                busqueda = input("Ingrese palabra o titulo que desea buscar: ")
                biblioteca.buscar_libro(busqueda)

            elif opcion == 5:
                titulo = input("Título del libro a prestar: ")
                biblioteca.prestar_libro(titulo)

            elif opcion == 6:
                titulo = input("Titulo del libro que desea devolver: ")
                biblioteca.devolver_libro(titulo)

            elif opcion == 7:
                guardar_datos(biblioteca)
                print("Guardando información...")
                break
            else:
                print("Por favor ingresa una opción válida (1-4).")
        except ValueError:
            print("Debes ingresar un número.")
        except LibroNotFoundError as e:
            print(f'Error: {e}')

main()