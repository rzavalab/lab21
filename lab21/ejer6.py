# main.py
from figura import Rectangulo, Triangulo, Circulo

figuras = [
    Rectangulo(40, 35),
    Triangulo(66),
    Circulo(31)
]

for figura in figuras:
    print(type(figura).__name__)
    print("Área:", round(figura.area(), 2))
    print("Perímetro:", round(figura.perimetro(), 2))
