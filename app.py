import math
print("Hola mundo")

# -------- HOTFIX VALIDACION --------
def pedir_numero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: solo se permiten números. Intenta de nuevo.")
            
# ------# -------- FIGURAS --------
def cuadrado():
    lado = pedir_numero("Ingresa el lado: ")
    area = lado ** 2
    perimetro = 4 * lado
    
    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")


def rectangulo():
    base = pedir_numero("Ingresa la base: ")
    altura = pedir_numero("Ingresa la altura: ")
    
    area = base * altura
    perimetro = 2 * (base + altura)

    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")


def circulo():
    radio = pedir_numero("Ingresa el radio: ")

    area = math.pi * radio**2
    perimetro = 2 * math.pi * radio

    print(f"Área: {area:.2f}")
    print(f"Perímetro: {perimetro:.2f}")


def triangulo():
    lado1 = pedir_numero("Lado 1: ")
    lado2 = pedir_numero("Lado 2: ")
    lado3 = pedir_numero("Lado 3: ")
    altura = pedir_numero("Altura: ")

    area = (lado1 * altura) / 2
    perimetro = lado1 + lado2 + lado3

    print(f"Área: {area}")
    print(f"Perímetro: {perimetro}")


# -------- MENU --------
def menu():
    while True:
        print("\n--- CALCULADORA GEOMÉTRICA ---")
        print("1. Cuadrado")
        print("2. Rectángulo")
        print("3. Círculo")
        print("4. Triángulo")
        print("5. Salir")

        opcion = input("Selecciona opción: ")

        if opcion == "1":
            cuadrado()
        elif opcion == "2":
            rectangulo()
        elif opcion == "3":
            circulo()
        elif opcion == "4":
            triangulo()
        elif opcion == "5":
            print("Adiós")
            break
        else:
            print("Opción inválida")


# -------- MAIN --------
if __name__ == "__main__":
    print("Hola mundo")
    menu()