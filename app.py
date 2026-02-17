import math
print("Hola mundo")

def cuadrado():
    lado = float(input("Lado: "))
    area = lado * lado
    perimetro = 4 * lado
    print("Area:", area)
    print("Perimetro:", perimetro)

cuadrado()

def rectangulo():
    base = float(input("Base: "))
    altura = float(input("Altura: "))
    area = base * altura
    perimetro = 2 * (base + altura)
    print("Area:", area)
    print("Perimetro:", perimetro)

rectangulo()


def circulo():
    r = float(input("Radio: "))
    area = math.pi * r**2
    perimetro = 2 * math.pi * r
    print("Area:", area)
    print("Perimetro:", perimetro)

circulo()