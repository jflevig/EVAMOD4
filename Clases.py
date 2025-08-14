class LibroNotFoundError(Exception):
    pass

class Libro:

    def __init__(self, titulo, autor, anio_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.anio_publicacion = anio_publicacion
        self.__estado = "disponible" #Estado posibles: "disponible" y "prestado"

    def __str__(self):
        return f'Titulo: {self.titulo}, Autor: {self.autor}, Año: {self.anio_publicacion}, Estado: {self.__estado}'
    
    def get_estado(self):
        return self.__estado
    
    def set_estado(self, nuevo_estado):
        if nuevo_estado not in ("disponible", "prestado"):
            raise ValueError(f"Estado inválido: {nuevo_estado}")
        else:
            self.__estado = nuevo_estado

class Biblioteca:

    def __init__(self):
        self.lista_libros = []

    def agregar_libro(self, libro):
        self.lista_libros.append(libro)
    
    def eliminar_libro(self, titulo_libro):
        verificador = "NoEncontrado" #Variable que cambiará si se encuentra un libro con el nombre indicado en la lista de libros.
        for libro in self.lista_libros:
            if libro.titulo.lower() == titulo_libro.lower(): #Para búsqueda más sencilla no se distinguen mayúsculas.
                self.lista_libros.remove(libro)
                print(f'{libro.titulo} ha sido eliminado exitosamente.')
                verificador = "Encontrado"
                break

        if verificador == "NoEncontrado":
            raise LibroNotFoundError("Libro no encontrado.")
                
    def listar_libros(self):
        print("Listado de Libros:")
        print("-" * 65)
        print(f"{'Título':<30} {'Producto':<20} {'Estado':<10}")
        print("-" * 65)

        for libro in self.lista_libros:
            print(f"{libro.titulo:<30} {libro.autor:<20} {libro.get_estado():<10}")

        print("-" * 65)

    def buscar_libro(self, busqueda):
        verificador = "NoEncontrado" #Variable que cambiará si se encuentra un libro con el nombre indicado en la lista de libros.
        lista_busqueda = []
        for libro in self.lista_libros:
            if busqueda.lower() in libro.titulo.lower(): #Para búsqueda más sencilla no se distinguen mayúsculas.
                lista_busqueda.append(libro)
                verificador = "Encontrado"

        if verificador == "NoEncontrado":
            raise LibroNotFoundError(f'No se han encontrado resultados para "{busqueda}"')
        
        print("Resultados Búsqueda:")
        print("-" * 65)
        print(f"{'Título':<30} {'Producto':<20} {'Estado':<10}")
        print("-" * 65)

        for libro in lista_busqueda:
            print(f"{libro.titulo:<30} {libro.autor:<20} {libro.get_estado():<10}")

        print("-" * 65)

    def prestar_libro(self, titulo_libro):
        verificador = "NoEncontrado" #Variable que cambiará si se encuentra un libro con el nombre indicado en la lista de libros.
        for libro in self.lista_libros:
            if libro.titulo.lower() == titulo_libro.lower(): #Para búsqueda más sencilla no se distinguen mayúsculas.
                verificador = "Encontrado"
                if libro.get_estado() == "disponible":
                    libro.set_estado("prestado")
                    print(f'{libro.titulo} ha sido prestado')
                    break
                else:
                    print(f"{libro.titulo} no se encuentra disponible para prestar")

        if verificador == "NoEncontrado":
            raise LibroNotFoundError(f'{titulo_libro} no existe.')

    def devolver_libro(self, titulo_libro):
        verificador = "NoEncontrado" #Variable que cambiará si se encuentra un libro con el nombre indicado en la lista de libros.
        for libro in self.lista_libros:
            if libro.titulo.lower() == titulo_libro.lower(): #Para búsqueda más sencilla no se distinguen mayúsculas.
                verificador = "Encontrado"
                if libro.get_estado() == "prestado":
                    libro.set_estado("disponible")
                    print(f'{libro.titulo} ha sido devuelto')
                    break
                else:
                    print(f"{libro.titulo} no ha sido prestado.")

        if verificador == "NoEncontrado":
            raise LibroNotFoundError(f'{titulo_libro} no existe.')

class LibroDigital(Libro):

    def __init__(self, titulo, autor, anio_publicacion, formato):
        super().__init__(titulo, autor, anio_publicacion)
        self.formato = formato



