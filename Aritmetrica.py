#Crea un algoritmo que funcione como calculadora aritmetrica 
import math
import fractions


def calculadora_aritmetrica(num1, num2, operacion):

    if operacion == "+":
        return num1 + num2

    elif operacion == "-":
        return num1 - num2

    elif operacion == "*":
        return num1 * num2

    elif operacion == "/":
        if num2 == 0:
            return "Error: no se puede dividir entre cero."
        return num1 / num2

    elif operacion == "**":
        return num1 ** num2

    elif operacion == "raiz":
        if num1 < 0:
            return "Error: no existe raíz real de un número negativo."
        return math.sqrt(num1)

    elif operacion == "%":
        return num1 * (num2 / 100)

    elif operacion == "modulo":
        if num2 == 0:
            return "Error: no se puede dividir entre cero."
        return num1 % num2

    elif operacion == "fraccion":
        return fractions.Fraction(num1) / fractions.Fraction(num2)

    else:
        return "Operacion no valida."


def main():
    try:
        num1 = float(input("\nSelecciona tu primer numero: "))
        num2 = float(input("Selecciona tu segundo numero: "))

        print("\nOperaciones disponibles:")
        print("+  -  *  /  **  raiz  %  modulo  fraccion")

        operacion = input("\nElige la operacion: ").strip().lower()

        resultado = calculadora_aritmetrica(num1, num2, operacion)

        print(f"\nResultado: {resultado}")

    except ValueError:
        print("Error: debes ingresar valores numericos validos.")

    except OverflowError:
        print("Error: resultado demasiado grande.")


if __name__ == "__main__":
    main()
