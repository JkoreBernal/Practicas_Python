import math
import os
import turtle


def dato_triangulo():
  lados = [
      pedir_medida(f"Proporciona la medida del lado {i}: ", maximo=100)
      for i in range(1, 4)
  ]
  a, b, c = lados
  return a, b, c

def dato_cuadrado():
  lado = pedir_medida("Lado (enteros): ", solo_enteros=False)
  return lado

def dato_rectangulo():
  base = pedir_medida("Proporciona la medida de la base: ")
  altura = pedir_medida("Proporciona la medida de la altura: ")
  return base, altura

def dato_circulo():
  radio = pedir_medida(
          "Proporciona la medida del radio, pueden ser decimales (solo números): ",
          maximo=7,
      )
  return radio

def dato_trapecio():
  while True:
    base_mayor = pedir_medida("Proporciona la base mayor: ")
    base_menor = pedir_medida("Proporciona la base menor: ")
    altura = pedir_medida("Proporciona la altura: ")
    if base_menor > base_mayor:       
      print("La base menor debe ser más chica que la base mayor.")
      continue
    return base_mayor, base_menor, altura

def dato_rombo():
  while True:
        diag_mayor = pedir_medida("Proporciona la diagonal mayor (D): ")
        diag_menor = pedir_medida("Proporciona la diagonal menor (d): ")
        if diag_menor < diag_mayor:
          break
        print("La diagonal menor debe ser más chica que la diagonal mayor.")
  
        escala = 15
        mitad_d_mayor = (diag_mayor * escala) / 2
        mitad_d_menor = (diag_menor * escala) / 2
  
        return mitad_d_mayor, mitad_d_menor

def dato_pentagono():
  lado = pedir_medida("Proporciona la medida del lado: ", solo_enteros=False)
  return lado 

def dato_hexagono():
  lado = pedir_medida("Proporciona la medida del lado: ", solo_enteros=False)
  return lado 

def datos(figura):
  if figura == "triangulo":
    return dato_triangulo()
  elif figura == "cuadrado":
    return dato_cuadrado()
  elif figura == "rectangulo":
    return dato_rectangulo()
  elif figura == "circulo":
    return dato_circulo()
  elif figura == "trapecio":
    return dato_trapecio()
  elif figura == "rombo":
    return dato_rombo()
  elif figura == "pentagono":
    return dato_pentagono()
  elif figura == "hexagono":
    return dato_hexagono()
  else:
    print("Opcion invalida intenta nuevamente")


# Esta funcion muestra las propidades de las figuras(lados, vertices y clasificaciones.)
def mostrar_propiedades(lados, vertices, angulos, clasificacion):
  print("\n--- Propiedades ---")
  print("Número de lados:", lados)
  print("Número de vértices:", vertices)
  print("Número de ángulos:", angulos)
  print("Tipo de figura:", clasificacion)


# Esta funcion limpia la pantalla cada vez que la llamas
def limpiar_pantalla():
  os.system("cls" if os.name == "nt" else "clear")


# Esta funcion permite inicar un nuevo lienzo, evitando errores en turtle
def iniciar_lienzo():
  try:
    turtle.clearscreen()
  except turtle.Terminator:
    turtle.TurtleScreen._RUNNING = True

  t = turtle.Turtle()
  t.pensize(3)
  return t


# Esta funcion permite dibujar un triangulo usando las variables de la figura(dibuja un triangulo)
def dibujar_triangulo(t, lado_a, lado_b, angulo_c):
  for _ in range(1):
    t.color("blue")
    t.forward(lado_a)
    t.left(180 - angulo_c)
    t.forward(lado_b)
    t.goto(0, 0)


# Esta funcion permte dibujar un cuadrado usando las variables de la figura (dibuja un cuadrado)
def dibujar_cuadrado(t, lado):
  for _ in range(4):
    t.forward(lado * 20)
    t.left(90)


# Esta funcion permite dibujar un rectangulo usando las variables de la figura (dibuja un rectangulo)
def dibujar_rectangulo(t, base, altura):
  for _ in range(2):
    t.forward(base * 20)
    t.left(90)
    t.forward(altura * 20)
    t.left(90)


# Esta funcion permite dibujar un circulo usando las variables de la figura (dibuja un circulo)
def dibujar_circulo(t, radio):
  t.circle(radio * 20)


# Esta funcion permite dibujar un trapecio usando las variables de la figura(dibuja un trapecio)
def dibujar_trapecio(t, B, b, h, desfase):
  t.forward(B)
  t.goto(B - desfase, h)
  t.goto(desfase, h)
  t.goto(0, 0)


# Esta funcion permite dibujar un rombo usando las variables de la figura(dibuja un rombo)
def dibujar_rombo(t, mitad_d_mayor, mitad_d_menor):
  t.penup()
  t.goto(0, mitad_d_mayor)
  t.pendown()
  t.goto(mitad_d_menor, 0)
  t.goto(0, -mitad_d_mayor)
  t.goto(-mitad_d_menor, 0)
  t.goto(0, mitad_d_mayor)


# Esta funcion permite dibujar un pentagono usando las variables de la figura(dibuja un pentagono)
def dibujar_pentagono(t, lado):
  for _ in range(5):
    t.forward(lado * 15)
    t.left(72)


# Esta funcion permite dibujar un hexagono usando las variables de la figura (dibuja un hexagono)
def dibujar_hexagono(t, lado):
  for _ in range(6):
    t.forward(lado * 15)
    t.left(60)


# Esta funcion permite llamar a las demas funciones que usan variables de la figura, usando los datos de sus variables
def dibujar(figura, **datos):
  t = iniciar_lienzo()

  if figura == "triangulo":
    dibujar_triangulo(t, datos["lado_a"], datos["lado_b"], datos["angulo_c"])
  elif figura == "cuadrado":
    dibujar_cuadrado(t, datos["lado"])
  elif figura == "rectangulo":
    dibujar_rectangulo(t, datos["base"], datos["altura"])
  elif figura == "circulo":
    dibujar_circulo(t, datos["radio"])
  elif figura == "trapecio":
    dibujar_trapecio(t, datos["B"], datos["b"], datos["h"], datos["desfase"])
  elif figura == "rombo":
    dibujar_rombo(t, datos["mitad_d_mayor"], datos["mitad_d_menor"])
  elif figura == "pentagono":
    dibujar_pentagono(t, datos["lado"])
  elif figura == "hexagono":
    dibujar_hexagono(t, datos["lado"])
  else:
    print(f"No hay dibujo configurado para: {figura}")


# Esta funcion pide las medidas de las figuras con control de errores e intentos permitidos
def pedir_medida(mensaje, minimo=0, maximo=15, solo_enteros=False):
  while True:
    entrada = input(mensaje).strip()
    try:
      valor = int(entrada) if solo_enteros else float(entrada)
      if minimo < valor <= maximo:
        return valor
      print(
          f"El número debe ser mayor a {minimo} y máximo {maximo} para que"
          " quepa en pantalla."
      )
    except ValueError:
      if solo_enteros:
        print("Solo se aceptan números enteros (sin decimales ni letras).")
      else:
        print("Solo se aceptan números (no letras ni símbolos).")


# Esta funcion permite elejir una figura geometrica evitando repetir codigo y reutilizar su uso en otras funciones
def geometricas():
  return input(
      "\nFiguras disponibles:\n\n"
      "1: Triángulo\n2: Cuadrado\n3: Rectángulo\n4: Círculo\n"
      "5: Trapecio\n6: Rombo\n7: Pentágono regular\n8: Hexágono regular\n0: Regresar\n\n"
      "Elige una opción: "
  ).strip()


# Esta funcion permite capturar los datos de las figuras en las variables(clasifica 3 tipos de triangulos diferentes)
def figuras():
  limpiar_pantalla()
  opcion = geometricas()

  # Triangulo (Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  if opcion == "1":
    clasificacion = "Triángulo"
    while True:
      a, b, c = datos("triangulo")
      if (a + b > c) and (a + c > b) and (b + c > a):
        if a == b == c:
          clasificacion = "Triángulo Equilátero"
        elif a == b or a == c or b == c:
          clasificacion = "Triángulo Isósceles"
        else:
          clasificacion = "Triángulo Escaleno"

        mostrar_propiedades(3, 3, 3, clasificacion)

        cos_c = (a**2 + b**2 - c**2) / (2 * a * b)
        cos_c = max(-1.0, min(1.0, cos_c))  # Evita error de flotante en acos
        angulo_c = math.degrees(math.acos(cos_c))

        escala = 200 / max(a, b, c)
        dibujar("triangulo", lado_a=a * escala, lado_b=b * escala, angulo_c=angulo_c)
        break
      else:
        print(
            "\nError: Con esas medidas no se puede formar un triángulo. Intenta"
            " nuevamente.\n"
        )

  # Cuadrado (Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "2":
    lado = datos("cuadrado")
    mostrar_propiedades(4, 4, 4, "Cuadrado")
    dibujar("cuadrado", lado=lado)

  # Rectangulo (Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "3":
    while True:
      base, altura = datos("rectangulo")
      if base != altura:
        break
      print("La base y la altura no pueden medir lo mismo, eso sería un cuadrado.")

    mostrar_propiedades(4, 4, 4, "Rectángulo")
    dibujar("rectangulo", base=base, altura=altura)

  # Circulo(Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "4":
    radio = datos("circulo")
    mostrar_propiedades(0, 0, 0, "Círculo")
    dibujar("circulo", radio=radio)

  # Trapecio (Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "5":
    while True:
      base_mayor, base_menor, altura = datos("trapecio")
      if base_menor < base_mayor:
        break
      print("La base menor debe ser más chica que la base mayor.")

    mostrar_propiedades(4, 4, 4, "Trapecio")

    escala = 20
    B, b, h = base_mayor * escala, base_menor * escala, altura * escala
    desfase = (B - b) / 2

    dibujar("trapecio", B=B, b=b, h=h, desfase=desfase)

  # Rombo(Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "6":
    mitad_d_mayor, mitad_d_menor = datos("rombo")

    mostrar_propiedades(4, 4, 4, "Rombo")

    dibujar("rombo", mitad_d_mayor=mitad_d_mayor, mitad_d_menor=mitad_d_menor)

  # Pentagono (Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "7":
    lado = datos("pentagono")
    mostrar_propiedades(5, 5, 5, "Pentágono regular")
    dibujar("pentagono", lado=lado)

  # Hexagono(Pide medidas de los lados, muestra sus propiedades y dibuja la figura.)
  elif opcion == "8":
    lado = datos("hexagono")
    mostrar_propiedades(6, 6, 6, "Hexágono regular")
    dibujar("hexagono", lado=lado)

  else:
    print("Opción no válida, intenta de nuevo.")
    return

  input("\nPresiona Enter para continuar (y cierra la ventana de turtle si sigue abierta)...")


# Esta funciin permite clasificar verficar y y realizar operaciones con angulos(tambien distingue triangulos)
def angulo():
  while True:
    menu_2 = input(
        "\n¿Qué deseas hacer?\n"
        "1: Clasificar un ángulo (0° a 360°)\n"
        "2: Verificar y clasificar un triángulo (3 ángulos)\n"
        "3: Realizar una operación (suma, resta, grados/radianes)\n"
        "0: Volver al menú principal\n"
        "Elige una opción: "
    ).strip()

    # Clasifica un angulo de 0 a 360
    if menu_2 == "1":
      limpiar_pantalla()
      ang = pedir_medida("Ingresa un ángulo de 0 a 360 grados: ", minimo=-0.0001, maximo=360)
      if ang == 0 or ang == 360:
        print("Ángulo Completo (o nulo en 0°).")
      elif 0 < ang < 90:
        print("Ángulo Agudo.")
      elif ang == 90:
        print("Ángulo Recto.")
      elif 90 < ang < 180:
        print("Ángulo Obtuso.")
      elif ang == 180:
        print("Ángulo Llano.")
      else:
        print("Ángulo Cóncavo.")

    # verifica y clasiica angulos y traingulos
    elif menu_2 == "2":
      limpiar_pantalla()
      while True:
        angulos = [
            pedir_medida(
                f"Proporciona el ángulo {i} (solo enteros): ",
                maximo=178,
                solo_enteros=True,
            )
            for i in range(1, 4)
        ]
        ang1, ang2, ang3 = angulos
        if (ang1 > 0 and ang2 > 0 and ang3 > 0) and (ang1 + ang2 + ang3 == 180):
          if 90 in (ang1, ang2, ang3):
            clasificacion = "Triángulo Rectángulo"
          elif max(ang1, ang2, ang3) > 90:
            clasificacion = "Triángulo Obtusángulo"
          else:
            clasificacion = "Triángulo Acutángulo"

          print("¡Es un triángulo válido!")
          mostrar_propiedades(3, 3, 3, clasificacion)

          base = 200
          lado_b = base * math.sin(math.radians(ang1)) / math.sin(math.radians(ang3))
          t = iniciar_lienzo()
          t.color("green")
          t.forward(base)
          t.left(180 - ang2)
          t.forward(lado_b)
          t.goto(0, 0)
          break
        print(
            "\nError: Los ángulos deben ser mayores a 0 y sumar exactamente"
            " 180°. Intenta nuevamente.\n"
        )

    # Realiza operaciones con angulos (suma, resta, grados a radianes, rasianes a grados)
    elif menu_2 == "3":
      limpiar_pantalla()
      op = input(
          "\nOperación:\n"
          "a: Suma de dos ángulos\n"
          "b: Resta de dos ángulos\n"
          "c: Grados a radianes\n"
          "d: Radianes a grados\n"
          "Elige una opción: "
      ).lower().strip()

      # Suma
      if op == "a":
        a1 = pedir_medida("Ángulo 1 (grados): ", minimo=-360, maximo=360)
        a2 = pedir_medida("Ángulo 2 (grados): ", minimo=-360, maximo=360)
        print(f"Resultado: {a1 + a2}°")
      # Resta
      elif op == "b":
        a1 = pedir_medida("Ángulo 1 (grados): ", minimo=-360, maximo=360)
        a2 = pedir_medida("Ángulo 2 (grados): ", minimo=-360, maximo=360)
        print(f"Resultado: {a1 - a2}°")
      # Grados a radianes
      elif op == "c":
        grados = pedir_medida("Ángulo en grados: ", minimo=-360, maximo=360)
        print(f"Equivale a {math.radians(grados):.4f} radianes")
      # Radianes a grados
      elif op == "d":
        rad = pedir_medida("Ángulo en radianes: ", minimo=-100, maximo=100)
        print(f"Equivale a {math.degrees(rad):.4f} grados")
      else:
        print("Operación no válida.")

    # Permite salir del programa al menu principal
    elif menu_2 == "0":
      break
    else:
      print("Opción no válida, intenta de nuevo.")


def areas():
  while True:
    limpiar_pantalla()
    print("\nSelecciona una figura para conocer su area")
    opcion = geometricas()
    if opcion == "1":
      a, b, c = datos("triangulo")        # 1. Abres la caja y guardas cada lado en su variable
      if (a + b > c) and (a + c > b) and (b + c > a):  # 2. Revisas que sí sea triángulo
        s = (a + b + c) / 2               # 3. Ahora sí calculas
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print(f"Area: {area}")
      else:
        print("Esas medidas no forman un triángulo.")
      input("Presiona Enter para continuar...")  # 4. Pausa para alcanzar a leer

    elif opcion == "2":
      lado = datos("cuadrado")
      area = lado * lado
      print("Area del cuadrado:", area)
      input("Presiona Enter para continuar...")
    elif opcion == "3":
      base, altura = datos("rectangulo")
      area = base * altura
      print("Area del rectángulo:", area)
      input("Presiona Enter para continuar...")

    elif opcion == "4":
      radio = datos("circulo")
      area = math.pi * (radio ** 2)
      print(f"Area: {area:.2f}")
      input("Presiona Enter  para continuar...")

    elif opcion == "5":
      base_mayor, base_menor, altura = datos("trapecio")
      area = ((base_mayor + base_menor) * altura) / 2
      print(f"Área: {area}")
      input("Presiona Enter  para continuar...")

    elif opcion == "6":
      mitad_d_mayor, mitad_d_menor = datos("rombo")
      area = mitad_d_mayor * mitad_d_menor
      print(f"Área: {area}")
      input("Presiona Enter para continuar...")

    elif opcion == "7":
      lado = datos("pentagono")
      apotema = lado / (2 * math.tan(math.radians(36)))
      print(f"Apotema: {apotema:.2f}")  # Salida: Apotema: 4.13

      perimetro = 5 * lado 
      area = (perimetro * apotema) / 2 
      print(f"Área: {area:.2f}")        # Salida: Área: 61.94
      input("Presiona Enter para continuar...")

    elif opcion == "8":
      lado = datos("hexagono")
      apotema = lado / (2 * math.tan(math.radians(30)))
      print(f"Apotema: {apotema:.2f}")

      perimetro = 6 * lado
      area = (perimetro * apotema) / 2 
      print(f"Área: {area:.2f}")

      input("Presiona Enter para continuar...")

    elif opcion in {"9"}:
      print(f"Opción {opcion} en construcción...")
      input("Presiona Enter para continuar...")

    elif opcion == "0":
      print("Regresando al menu principal")
      break

    else:
      print("Opción inválida, elige una opción disponible.")
      input("Presiona Enter para continuar...")


# Este es el menu principal del programa
while True:
  limpiar_pantalla()
  menu = input("""
    Selecciona una operación:

    1: Figuras geométricas
    2: Ángulos
    3: Áreas
    4: Perímetros
    5: Volúmenes
    6: Distancias
    7: Plano cartesiano
    8: Conversión de unidades
    9: Análisis geométrico
    0: Salir

    Escribe el número de tu opción: """).strip().lower()

  if menu == "1":
    figuras()
  elif menu == "2":
    limpiar_pantalla()
    angulo()
  elif menu == "3":
    limpiar_pantalla()
    areas()
  elif menu in {"4", "5", "6", "7", "8", "9"}:
    print(f"Opción {menu} en construcción...")
    input("Presiona Enter para continuar...")
  elif menu == "0":
    print("Saliendo del programa...")
    break
  else:
    print("Opción inválida, elige una opción disponible.")
    input("Presiona Enter para continuar...")
                
"""        

    --------------------------------------------------
    3. ÁREAS
    --------------------------------------------------

        PERMITIR seleccionar una figura.

        SOLICITAR sus dimensiones.

        CALCULAR:

            Área del triángulo.
            Área del cuadrado.
            Área del rectángulo.
            Área del círculo.
            Área del trapecio.
            Área del rombo.
            Área del pentágono regular.
            Área del hexágono regular.

        MOSTRAR el resultado.


    --------------------------------------------------
    4. PERÍMETROS
    --------------------------------------------------

        SOLICITAR una figura.

        SOLICITAR las longitudes necesarias.

        CALCULAR el perímetro correspondiente.

        PARA polígonos regulares:

            Solicitar número de lados.
            Solicitar longitud de cada lado.
            Calcular el perímetro.

        MOSTRAR el resultado.


    --------------------------------------------------
    5. VOLÚMENES
    --------------------------------------------------

        MOSTRAR sólidos geométricos:

            Cubo.
            Prisma rectangular.
            Cilindro.
            Esfera.
            Cono.
            Pirámide.

        SOLICITAR el sólido.

        SOLICITAR sus dimensiones.

        CALCULAR su volumen.

        MOSTRAR el resultado.


    --------------------------------------------------
    6. DISTANCIAS
    --------------------------------------------------

        SOLICITAR dos puntos:

            Punto A (X1, Y1).
            Punto B (X2, Y2).

        CALCULAR la distancia entre ambos puntos.

        CALCULAR:

            Diferencia horizontal.
            Diferencia vertical.
            Distancia euclidiana.

        MOSTRAR los resultados.


    --------------------------------------------------
    7. PLANO CARTESIANO
    --------------------------------------------------

        SOLICITAR las coordenadas de un punto.

        IDENTIFICAR su ubicación:

            Primer cuadrante.
            Segundo cuadrante.
            Tercer cuadrante.
            Cuarto cuadrante.
            Eje X.
            Eje Y.
            Origen.

        SOLICITAR dos puntos adicionales.

        CALCULAR la pendiente de la recta.

        DETERMINAR si la recta es:

            Creciente.
            Decreciente.
            Horizontal.
            Vertical.

        CALCULAR el punto medio entre dos coordenadas.

        MOSTRAR los resultados.


    --------------------------------------------------
    8. CONVERSIÓN DE UNIDADES
    --------------------------------------------------

        PERMITIR conversiones:

            Milímetros.
            Centímetros.
            Metros.
            Kilómetros.

        REALIZAR conversiones entre unidades.

        PERMITIR conversiones de:

            Grados a radianes.
            Radianes a grados.

        MOSTRAR el resultado.


    --------------------------------------------------
    9. ANÁLISIS GEOMÉTRICO
    --------------------------------------------------

        SOLICITAR los datos de una figura.

        CALCULAR sus propiedades disponibles:

            Área.
            Perímetro.
            Volumen, si corresponde.
            Ángulos.
            Dimensiones.

        VALIDAR que las dimensiones sean posibles.

        IDENTIFICAR errores geométricos.

        MOSTRAR un informe con todos los resultados.


    --------------------------------------------------
    FINALIZAR
    --------------------------------------------------

        REGRESAR al menú principal.

FIN
    
    """