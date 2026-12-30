
def calculadora_algebraica():
    operacion = input("\nSelecciona una operacion (1: expresiones, 2: ecuaciones, 3: funciones, 4: desigualdades): ").lower()

    # Expresiones :
    if operacion == "1":
        # 1. Pedir los datos
        a = float(input("Proporciona el valor de 'a': "))
        x = float(input("Proporciona el valor de 'x': "))
        c = float(input("Proporciona el valor de 'c' (usa signo negativo si resta): "))
        
        potencia = input("¿X tiene potencia? (si/no): ").lower()
        if potencia == "si":
            exponente = int(input("¿A qué número está potenciado?: "))
        else:
            exponente = 1

        # 2. Calcular paso a paso usando la jerarquía
        x_potenciada = x ** exponente          # Paso 1: Exponente
        multiplicacion = a * x_potenciada      # Paso 2: Multiplicación
        resultado = multiplicacion + c         # Paso 3: Suma/Resta

        # 3. Mostrar el resultado
        print(f"\nExpresión: {a}({x})^{exponente} + ({c})")
        print(f"Resultado final: {resultado}")

    # Ecuaciones:
    elif operacion == "2":

        #Solicitar los coeficientes A, B y C, para no limitarnos a solo un ejercicio.
        a = float(input("Proporciona el valor de 'a': "))
        b = float(input("Proporciona el valor de 'b': "))
        c = float(input("Proporciona el valor de 'c': "))

        # 2. Calcular paso a paso usando la ecuacion:
        resta = c - b                          # Paso 1: Resta
        division = resta / a                   # Paso 2: Division
        resultado = division

        # 3. Mostrar el resultado
        print(f"X es igual a: {resultado}")

    elif operacion == "3":

        # 1.Solicitar una funcion lineal f(x) = AX + B
        a = float(input("Proporciona el valor de 'a': "))
        b = float(input("Proporciona el valor de 'b': "))
        x = float(input("Proporciona el valor de 'x': "))
        c = x

        # 2.Preguntar si tiene potenia 
        potencia = input("¿X tiene potencia? (si/no): ").lower()
        if potencia == "si":
            exponente = int(input("¿A qué número está potenciado?: "))
        else:
            exponente = 1

        # 3.Evaluar la funcion utilizando el valor de x
        x_potenciada = x ** exponente
        multiplicacion = a * x_potenciada
        resultado = multiplicacion + b

        # 4.Mostrar el resultado 
        print("f", (x), "=", resultado)

    #Desigualdades
    elif operacion == "4":
        # 1.Solicita dos valores
        a = float(input("Proporciona el valor de 'a': "))
        b = float(input("Proporciona el valor de 'b': "))

        # 2 y 3 comparalos y mostrar si es verdadero o falso 
        print("Mayor que: ", a > b )
        print("Menor que: ", a < b)
        print("Mayor o igual que: ", a >= b)
        print("Menor o igual que: ", a <= b)
        print("Son iguales: ", a == b)
        print("No es igual: ", a != b)

    else:
        print("Opción en construcción...")

# ¡Importante! Llamar a la función principal para que arranque el programa
calculadora_algebraica()
