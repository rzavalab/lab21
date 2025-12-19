from abc import ABC, abstractmethod

class Figura(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetro(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

class Triangulo(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return (self.lado ** 2 * 3 ** 0.5) / 4

    def perimetro(self):
        return 3 * self.lado

import math

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

figuras = [
    Rectangulo(4, 5),
    Triangulo(6),
    Circulo(3)
]

for figura in figuras:
    print(type(figura).__name__)
    print("Área:", round(figura.area(), 2))
    print("Perímetro:", round(figura.perimetro(), 2))