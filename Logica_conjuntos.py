# Crea un algoritmo de operaciones logicas

def leer_valor(mensaje):
    while True:
        valor = input(mensaje).strip().lower()
        if valor in ("true", "t", "verdadero", "v", "1", "si", "sí"):
            return True
        if valor in ("false", "f", "falso", "0", "no"):
            return False
        print("Entrada inválida. Escribe True/False, V/F, Si/No o 1/0.")

# 1. Proposiciones logicas:
def proposicion():
    a = leer_valor("Ingresa el valor booleano de 'a' (True/False): ")
    b = leer_valor("Ingresa el valor booleano de 'b' (True/False): ")

    print(f"a AND b: {a and b}")
    print(f"a OR b:  {a or b}")
    print(f"NOT a:   {not a}")
    print(f"NOT b:   {not b}")
    print(f"a XOR b: {a != b}")

# 2. Conectores logicos:
def conectores():
    a = leer_valor("Ingresa el valor booleano de 'a' (True/False): ")
    b = leer_valor("Ingresa el valor booleano de 'b' (True/False): ")

    ambas_verdaderas = a and b
    alguna_verdadera = a or b
    son_diferentes = a != b

    print(f"Ambas son verdaderas: {ambas_verdaderas}")
    print(f"Alguna es verdadera:  {alguna_verdadera}")
    print(f"Son diferentes:       {son_diferentes}")

# 3. Conjuntos:
def conjuntos():
    entrada_1 = input("Ingresa los elementos del primer conjunto (separados por espacio): ")
    conjunto_a = set(entrada_1.split())

    entrada_2 = input("Ingresa los elementos del segundo conjunto (separados por espacio): ")
    conjunto_b = set(entrada_2.split())

    print("\n--- Resultados ---")
    print("Conjunto A:", conjunto_a)
    print("Conjunto B:", conjunto_b)

def uniones():
    entrada_a = input("Ingresa los elementos del primer conjunto (separados por espacio): ")
    conjunto_1 = set(entrada_a.split())

    entrada_b = input("Ingresa los elementos del segundo conjunto (separados por espacio): ")
    conjunto_2 = set(entrada_b.split())

    resultado_union = conjunto_1.union (conjunto_2)

    print("\n--- Resultados ---")
    print("Conjunto 1: ", conjunto_1 )
    print("Conjunto 2: ", conjunto_2)
    print("Union revuelto, sin duplicados de (A U B): ", resultado_union)
    print("Union ordenado de (A U B): ", sorted(resultado_union))

def intersecciones():
    entrada_x = input("Ingresa los elementos del primer conjunto (separados por espacio): ")
    elemento_1 = set(entrada_x.split())

    entrada_y = input("Ingresa los elementos del segundo conjunto (separados por espacio): ")
    elemento_2 = set(entrada_y.split())
    
    resultado_interseccion = elemento_1 & elemento_2
    
    print("\n--- Resultados ---")
    print("Conjunto 1: ", elemento_1 )
    print("Conjunto 2: ", elemento_2 )
    print("Interseccion revuelto, sin duplicados de (A n B): ", resultado_interseccion)
    print("Interseccion ordenado de (A n B): ", sorted(resultado_interseccion))

def diferencia():
    elemento_a = input("Ingresa los elementos del primer conjunto (separados por espacio): ")
    entrada_1 = set(elemento_a.split())

    elemento_b = input("Ingresa los elementos del segundo conjunto (separados por espacio): ")
    entrada_2 = set(elemento_b.split())

    resultado_diferencia = entrada_1.difference (entrada_2)

    eliminados_a = entrada_1 & entrada_2
    descartados_b = entrada_2 - entrada_1

    print("\n--- Resultados ---")
    print("Conjunto 1 (A): ", entrada_1 )
    print("Conjunto 2 (B): ", entrada_2)
    print("Diferencia de (A - B) ordenado: ", sorted(resultado_diferencia))
    print("Elementos eliminados de (A) ordenado: ", sorted(eliminados_a))
    print("Elementos descartados de (B) ordenado: ", sorted(descartados_b))

    total_fuera = len(eliminados_a) + len(descartados_b)
    todos_eliminados = eliminados_a | descartados_b

    print("Total de elementos fuera de (A - B): ", total_fuera)
    print("Elementos eliminados juntos ordenados: ", sorted(todos_eliminados))

# Menú principal en ciclo
while True:
    menu = input(
        "\nSelecciona una operacion (1: Proposiciones, 2: Conectores, "
        "3: Conjuntos, 4: Union, 5: Interseccion, 6: Diferencia, 0: Salir): "
    ).strip().lower()

    if menu == "1":
        proposicion()
    elif menu == "2":
        conectores()
    elif menu == "3":
        conjuntos()
    elif menu == "4":
        uniones()
    elif menu == "5":
        intersecciones()
    elif menu == "6":
        diferencia()
    elif menu in ("7", "8", "9"):
        print("Esta opción aún está en construcción.")
    elif menu == "0":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida, elige una opción disponible.")
