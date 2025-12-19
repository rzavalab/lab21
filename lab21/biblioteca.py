from libro import Libro
from librodigital import LibroDigital


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        print("\nLISTA DE LIBROS")
        for libro in self.libros:
            print(libro)

    def buscar_por_autor(self, autor):
        print(f"\nLibros de {autor}:")
        encontrados = False
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                print(libro)
                encontrados = True
        if not encontrados:
            print("No se encontraron libros de ese autor.")

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.prestar()
                return
        print("Libro no encontrado.")

biblioteca = Biblioteca()

libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967)
libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 1943)
libro3 = Libro("Don Quijote", "Miguel de Cervantes", 1605)

digital1 = LibroDigital("Python Básico", "Juan Pérez", 2020, "PDF", 5)
digital2 = LibroDigital("Aprende Java", "Juan Pérez", 2021, "EPUB", 8)

biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)
biblioteca.agregar_libro(digital1)
biblioteca.agregar_libro(digital2)

biblioteca.listar_libros()

biblioteca.prestar_libro("El principito")

for _ in range(5):
    biblioteca.prestar_libro("Python Básico")

biblioteca.prestar_libro("El principito")

biblioteca.buscar_por_autor("Juan Pérez")
