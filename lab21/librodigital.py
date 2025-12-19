
from libro import Libro
class LibroDigital(Libro):
    def __init__(self, titulo, autor, anio, formato, tamanoMB):
        super().__init__(titulo, autor, anio)
        self.formato = formato
        self.tamanoMB = tamanoMB

    def prestar(self):
        print(f"Libro digital '{self.titulo}' prestado (siempre disponible).")

    def __str__(self):
        return f"{self.titulo} | {self.autor} | {self.anio} | Digital ({self.formato}, {self.tamanoMB}MB)"
