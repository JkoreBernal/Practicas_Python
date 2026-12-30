from pathlib import Path

import math
import os
import turtle
from decimal import Decimal, ROUND_DOWN  # Pon esto arriba de tu archivo
import tkinter as tk
from tkinter import ttk

# ==========================================================
# VENTANA PRINCIPAL
# ==========================================================

ventana = tk.Tk()
ventana.title("Programa de Geometría")
ventana.geometry("1100x700")
ventana.minsize(900, 600)

# Configurar la distribución principal
ventana.grid_rowconfigure(0, weight=1)
ventana.grid_columnconfigure(1, weight=1)

# ==========================================================
# PANEL LATERAL
# ==========================================================

panel_menu = tk.Frame(
    ventana,
    bg="#202936",
    width=220
)

panel_menu.grid(
    row=0,
    column=0,
    sticky="ns"
)

panel_menu.grid_propagate(False)

# ==========================================================
# PANEL DE TRABAJO
# ==========================================================

panel_trabajo = tk.Frame(
    ventana,
    bg="#ffffff",
    width=400
)

panel_trabajo.grid(
    row=0,
    column=1,
    sticky="nsew"
)

panel_trabajo.grid_propagate(False)

# ==========================================================
# PANEL DE DIBUJO
# ==========================================================

panel_dibujo = tk.Frame(
    ventana,
    bg="#eeeeee"
)

panel_dibujo.grid(
    row=0,
    column=2,
    sticky="nsew"
)

ventana.grid_columnconfigure(2, weight=2)

# ==========================================================
# CAMBIAR CONTENIDO DEL PANEL
# ==========================================================

def limpiar_panel_trabajo():

    for elemento in panel_trabajo.winfo_children():
        elemento.destroy()


def mostrar_seccion(nombre):

    global salida, panel_captura

    limpiar_panel_trabajo()

    titulo = tk.Label(
        panel_trabajo,
        text=nombre,
        font=("Arial", 20, "bold"),
        bg="white"
    )
    titulo.pack(pady=20)

    funciones = {
      "Figuras geométricas": figuras,
      "Áreas": areas,
      "Perímetros": perimetros
    }

    # Si seleccionamos figuras  `1` geométricas, mostramos sus opciones
    if nombre in funciones:
        funcion = funciones[nombre]
        
        descripcion = tk.Label(
            panel_trabajo,
            text="Selecciona la figura que deseas trabajar:",
            font=("Arial", 11),
            bg="white"
        )
        descripcion.pack(pady=10)

        for texto, op in geometricas():

            boton = tk.Button(
                panel_trabajo,
                text=texto,
                font=("Arial", 11),
                command=lambda o=op, f=funcion: ejecutar_seguro(f, o)
            )

            boton.pack(fill="x", padx=40, pady=4)

        # PANEL DE CAPTURA
    panel_captura = tk.Frame(
        panel_trabajo,
        bg="white"
    )
    panel_captura.pack(fill="x", padx=10, pady=10)

    # PANEL DE RESULTADOS
    salida = tk.Text(
        panel_trabajo,
        height=12,
        state="disabled"
    )
    salida.pack(fill="both", expand=True, padx=10, pady=10)

# ==========================================================
# BOTONES DEL MENÚ
# ==========================================================

def agregar_boton(texto, nombre):

    boton = tk.Button(
        panel_menu,
        text=texto,
        font=("Arial", 11),
        bg="#344256",
        fg="white",
        activebackground="#526781",
        activeforeground="white",
        relief="flat",
        command=lambda: mostrar_seccion(nombre)
    )

    boton.pack(
        fill="x",
        padx=10,
        pady=5
    )
    
# ==========================================================
# CANVAS PARA TURTLE
# ==========================================================

canvas = tk.Canvas(
    panel_dibujo,
    bg="white",
    highlightthickness=0
)

canvas.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

pantalla = turtle.TurtleScreen(canvas)

#=========================================================
#LIMPIAR PANTALLA
#=========================================================

# Esta funcion limpia la pantalla cada vez que la llamas
def limpiar_pantalla():
  salida.config(state="normal")
  salida.delete("1.0", "end")
  salida.config(state="disabled")

#=================================================
# Crear una sola tortuga para todos los dibujos
#=================================================
t = turtle.RawTurtle(pantalla)
t.pensize(3)
t.speed(5)

titulo_menu = tk.Label(
    panel_menu,
    text="GEOMETRÍA",
    font=("Arial", 17, "bold"),
    bg="#202936",
    fg="white"
)

titulo_menu.pack(pady=25)

agregar_boton("Figuras geométricas", "Figuras geométricas")
agregar_boton("Ángulos", "Ángulos")
agregar_boton("Áreas", "Áreas")
agregar_boton("Perímetros", "Perímetros")
agregar_boton("Volúmenes", "Volúmenes")
agregar_boton("Distancias", "Distancias")
agregar_boton("Plano cartesiano", "Plano cartesiano")
agregar_boton("Conversión de unidades", "Conversión de unidades")
agregar_boton("Análisis geométrico", "Análisis geométrico")

# BOTONES ADICIONALES
tk.Button(
    panel_menu,
    text="Limpiar resultados",
    command=limpiar_pantalla
).pack(fill="x", padx=10, pady=8)

tk.Button(
    panel_menu,
    text="Salir",
    command=ventana.destroy
).pack(fill="x", padx=10, pady=5)

# ==========================================================
# PRUEBA DE TURTLE
# ==========================================================

def dibujar_prueba():

    t.reset()
    t.pensize(3)
    t.color("blue")

    for i in range(4):
        t.forward(120)
        t.left(90)

tk.Button(
    panel_menu,
    text="Probar dibujo",
    command=dibujar_prueba,
    bg="#167c55",
    fg="white"
).pack(fill="x", padx=10, pady=15)

# ==========================================================
# ADAPTACIÓN DE INPUT() Y PRINT() A TKINTER
# Las funciones originales pueden seguir usando input y print.
# ==========================================================

def input(mensaje=""):

    respuesta = tk.StringVar()

    etiqueta = tk.Label(
        panel_captura,
        text=mensaje,
        bg="white"
    )
    etiqueta.pack(anchor="w", padx=10, pady=5)

    entrada = tk.Entry(
        panel_captura,
        font=("Arial", 12)
    )
    entrada.pack(fill="x", padx=10, pady=5)

    entrada.focus_set()

    boton = tk.Button(
        panel_captura,
        text="Enviar",
        command=lambda: respuesta.set(entrada.get())
    )
    boton.pack(pady=5)

    entrada.bind(
        "<Return>",
        lambda evento: respuesta.set(entrada.get())
    )

    ventana.wait_variable(respuesta)

    valor = respuesta.get()

    etiqueta.destroy()
    entrada.destroy()
    boton.destroy()

    return valor

def print(*args, sep=" ", end="\n", **kwargs):

    texto = sep.join(str(arg) for arg in args) + end

    salida.config(state="normal")
    salida.insert("end", texto)
    salida.see("end")
    salida.config(state="disabled")

#======================================================================
# DATOS
#======================================================================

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
            escala = 15
            mitad_d_mayor = (diag_mayor * escala) / 2
            mitad_d_menor = (diag_menor * escala) / 2

            return mitad_d_mayor, mitad_d_menor

        print("La diagonal menor debe ser más chica que la diagonal mayor.")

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

#=======================================================================================
#Propiedades
#=======================================================================================

# Esta funcion muestra las propidades de las figuras(lados, vertices y clasificaciones.)
def mostrar_propiedades(lados, vertices, angulos, clasificacion):
  print("\n--- Propiedades ---")
  print("Número de lados:", lados)
  print("Número de vértices:", vertices)
  print("Número de ángulos:", angulos)
  print("Tipo de figura:", clasificacion)

#========================================================================
#LIMPIAR LIENZO
#========================================================================

# Esta funcion permite inicar un nuevo lienzo, evitando errores en turtle
def iniciar_lienzo():

    t.reset()
    t.pensize(3)
    t.speed(5)

    return t

#=================================================================================================
#DIBUJOS
#=================================================================================================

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

def mostrar_mensaje(mensaje, detalle=None):

    texto = str(mensaje)

    if detalle is not None:
        texto += "\n" + str(detalle)

    salida.config(state="normal")
    salida.insert("end", texto + "\n")
    salida.see("end")
    salida.config(state="disabled")

#=====================================
#MEDIDA
#=====================================

# Esta funcion pide las medidas de las figuras con control de errores e intentos permitidos
def pedir_medida(mensaje, minimo=0, maximo=15, solo_enteros=False):
    while True:
        try:
            entrada = input(mensaje).strip()
            valor = int(entrada) if solo_enteros else float(entrada)
            if minimo < valor <= maximo:
                return valor
            mostrar_mensaje(
                "Medida no válida",
                f"El número debe ser mayor a {minimo} y máximo {maximo}."
            )
        except ValueError as error:
            if str(error) == "Captura cancelada por el usuario.":
                raise
            if solo_enteros:
                mostrar_mensaje("Dato incorrecto", "Solo se aceptan números enteros.")
            else:
                mostrar_mensaje("Dato incorrecto", "Solo se aceptan números.")

#==================================
#GEOMETRICAS
#==================================

# Esta funcion permite elejir una figura geometrica evitando repetir codigo y reutilizar su uso en otras funciones
def geometricas():
  return [

        ("1: Triángulo", "1"),
        ("2: Cuadrado", "2"),
        ("3: Rectángulo", "3"),
        ("4: Círculo", "4"),
        ("5: Trapecio", "5"),
        ("6: Rombo", "6"),
        ("7: Pentágono regular", "7"),
        ("8: Hexágono regular", "8"),
        ("9: Polígono regular", "9")
  ]

#=============================================
#FIGURAS
#=============================================

# Esta funcion permite capturar los datos de las figuras en las variables(clasifica 3 tipos de triangulos diferentes)
def figuras(opcion=None):
    if opcion is None:
        opcion = input("Elige una figura (1-8): ").strip()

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
                cos_c = max(-1.0, min(1.0, cos_c))
                angulo_c = math.degrees(math.acos(cos_c))
                escala = 200 / max(a, b, c)
                dibujar("triangulo", lado_a=a * escala, lado_b=b * escala, angulo_c=angulo_c)
                break
            else:
                mostrar_mensaje("Triángulo no válido", "Con esas medidas no se puede formar un triángulo. Intenta nuevamente.")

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
      mostrar_mensaje("La base menor debe ser más chica que la base mayor.")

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
      mostrar_mensaje("Opción no válida, intenta de nuevo.")
      return

#==============================================
# ANGULOS
#==============================================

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
          
        mostrar_mensaje("Ángulos no válidos", "Los ángulos deben ser mayores a 0 y sumar exactamente 180°.")

    # Realiza operaciones con angulos (suma, resta, grados a radianes, rasianes a grados)
    elif menu_2 == "3":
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

# ==========================================================
# CONTROL DE ERRORES DE EJECUCIÓN
# ==========================================================

def ejecutar_seguro(funcion, *args):
    try:
        funcion(*args)
    except ValueError as error:
        if str(error) != "Captura cancelada por el usuario.":
            mostrar_mensaje("Error de dato", str(error))
    except turtle.Terminator:
        mostrar_mensaje("Turtle", "La ventana del dibujo se cerró.")
    except Exception as error:
        mostrar_mensaje("Error", f"Ocurrió un error:\n{error}")
        
#============================
# ANGULOS
#============================

def areas(opcion):
    
    if opcion == "1":
      a, b, c = datos("triangulo")        # 1. Abres la caja y guardas cada lado en su variable
      if (a + b > c) and (a + c > b) and (b + c > a):  # 2. Revisas que sí sea triángulo
        s = (a + b + c) / 2               # 3. Ahora sí calculas
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print(f"Area: {area}")
      else:
        print("Esas medidas no forman un triángulo.")

    elif opcion == "2":
      lado = datos("cuadrado")
      area = lado * lado
      print("Area del cuadrado:", area)
      

    elif opcion == "3":
      base, altura = datos("rectangulo")
      area = base * altura
      print("Area del rectángulo:", area)
      

    elif opcion == "4":
      radio = datos("circulo")
      area = math.pi * (radio ** 2)
      print(f"Area: {area:.2f}")
      

    elif opcion == "5":
      base_mayor, base_menor, altura = datos("trapecio")
      area = ((base_mayor + base_menor) * altura) / 2
      print(f"Área: {area}")
      

    elif opcion == "6":
      mitad_d_mayor, mitad_d_menor = datos("rombo")
      area = mitad_d_mayor * mitad_d_menor
      print(f"Área: {area}")
      

    elif opcion == "7":
      lado = datos("pentagono")
      apotema = lado / (2 * math.tan(math.radians(36)))
      print(f"Apotema: {apotema:.2f}")  # Salida: Apotema: 4.13

      perimetro = 5 * lado 
      area = (perimetro * apotema) / 2 
      print(f"Área: {area:.2f}")        # Salida: Área: 61.94
      

    elif opcion == "8":
      lado = datos("hexagono")
      apotema = lado / (2 * math.tan(math.radians(30)))
      print(f"Apotema: {apotema:.2f}")

      perimetro = 6 * lado
      area = (perimetro * apotema) / 2 
      print(f"Área: {area:.2f}")

    else:
      print("Opción inválida, elige una opción disponible.")


#============================
#PERIMETROS
#============================

def perimetros(opcion):

    if opcion == "1":
      a, b, c = datos("triangulo")        # 1. Abres la caja y guardas cada lado en su variable
      if (a + b > c) and (a + c > b) and (b + c > a):  # 2. Revisas que sí sea triángulo
        perimetro = (a + b + c)  
        print("El perimetro de este triangulo es: ", perimetro)

      else:
          print("Esas medidas no forman un triángulo.")

    elif opcion == "2":
      lado = datos("cuadrado")
      perimetro = (4 * lado)
      print("EL perimetro de un cuadrado es: ", perimetro)

    elif opcion == "3":
      base, altura = datos("rectangulo")
      perimetro = (2 * base) + (2 * altura)
      print("El perimetro del rectángulo es: ", perimetro)
    

    elif opcion == "4":
      radio_base = 1
      perimetro_base = 2 * math.pi
      radio = datos("circulo")
      perimetro = (radio * perimetro_base) / radio_base
      print(f"El perímetro del círculo es: {perimetro:.2f}")
     

    elif opcion == "5":
      print(f"Por el momento la altura cuanta como los lados de la figura")
      base_mayor, base_menor, altura = datos("trapecio")
      perimetro = base_mayor + base_menor + altura + altura 
      print(f"El perimetro del trapecio es:", perimetro)
    

    elif opcion == "6":
      lados = pedir_medida("Selecciona la medida de los lados del rombo")
      perimetro = 4 * lados
      print(f"El perimetro del rombo es:", perimetro)
     

    elif opcion == "7":
      lado = datos("pentagono")
      perimetro = 5 * lado
      print("El perimetro del pentagono es:", perimetro)
 

    elif opcion == "8":
      lado = datos("hexagono")
      perimetro = 6 * lado
      print("El perimetro del hexagono es:", perimetro)
     

    elif opcion == "9":
      num_lados = int(pedir_medida("Ingresa el número de lados (mínimo 3)"))
      if num_lados >= 3:
        lado = pedir_medida("Ingresa la longitud de cada lado")
        perimetro = num_lados * lado
        print(f"El perímetro del polígono regular de {num_lados} lados es: {perimetro}")
      else:
        print("Un polígono debe tener al menos 3 lados.")
      
    
    else:
        print("Opción inválida, elige una opción disponible.")
      
#===============================
# SOLIDOS
#===============================

def solidos():
  return input(
      "\nFiguras disponibles:\n\n"
      "1: Cubo\n2: Prisma rectangular\n3: Esfera\n4: Cono\n"
      "5: Piramide\n0: Regresar\n\n"
      "Elige una opción: "
  ).strip()

#===============================
#  VOLÚMENES
#===============================

def volumenes():
  while True:
    opcion = solidos()

    if opcion == "1":
      lado = float(input("Selecciona la medida de los lados: "))
      volumen = lado ** 3
      figura = "Cubo"
      print(f"Figura: {figura}, Volumen: {volumen} centimetros cúbicos")

    elif opcion == "2":
      ancho = float(input("Selecciona el ancho: "))
      largo = float(input("Selecciona el largo: "))
      altura = float(input("Selecciona la altura: "))
      volumen = ancho * largo * altura
      figura = "Prisma rectangular"
      print(f"Figura: {figura}, Volumen: {volumen} centimetros cúbicos")

    elif opcion == "3":
      radio = float(input("Ingresa el radio de la esfera: "))
      volumen = (4 / 3) * 3.14 * (radio ** 3)
      volumen_truncado = int(volumen * 100) / 100
      figura = "Esfera"
      print(f"Figura: {figura}, Volumen: {volumen_truncado} centimetros cubicos")
      

    elif opcion == "4":
      radio = float(input("Ingresa el radio del cono: "))
      altura = float(input("Ingresa la altura del cono: "))
      if radio < 0 or altura < 0:
          print("El radio y la altura deben ser valores positivos.")
      else:
          volumen = math.pi * radio ** 2 * altura / 3
          figura = "Cono"
          print(f"Figura: {figura}, Volumen: {volumen} centímetros cúbicos")

    elif opcion == "5":
      lado = Decimal(input("Ingresa la medida de la base: "))
      altura = Decimal(input("Ingresa la medida de la altura: "))
      volumen = ((lado ** 2) * altura) / Decimal("3")
      volumen = volumen.quantize(Decimal("0.01"), rounding=ROUND_DOWN)
      figura = "Pirámide"
      print(f"Figura: {figura}, Volumen: {volumen} centímetros cúbicos")

    elif opcion == "0":
      break
    else:
      print("Opción inválida, elige una opción disponible.")

#=============================
# DISTANCIAS
#=============================

def distancias():
  # 1. SOLICITAR los dos puntos (coordenadas X y Y por separado como números)
  print("--- Punto A ---")
  x1 = float(input("Ingresa X1: "))
  y1 = float(input("Ingresa Y1: "))

  print("--- Punto B ---")
  x2 = float(input("Ingresa X2: "))
  y2 = float(input("Ingresa Y2: "))

  # 2. CALCULAR diferencias y distancia euclidiana
  dif_horizontal = abs(x2 - x1)
  dif_vertical = abs(y2 - y1)
  distancia_euclidiana = math.sqrt(((x2 - x1) ** 2) + ((y2 - y1) ** 2))

  # 3. MOSTRAR los resultados
  print("\n--- Resultados ---")
  print(f"Diferencia horizontal: {dif_horizontal}")
  print(f"Diferencia vertical: {dif_vertical}")
  print(f"Distancia euclidiana: {distancia_euclidiana:.2f}")
  input("Presiona Enter para continuar...")

# ==========================================================
# PLANO CARTESIANO
# ==========================================================

def plano_cartesiano():
  # ---------------------------------------------------------
  # PARTE 1: Ubicación de un punto en el plano
  # ---------------------------------------------------------
  print("--- 1. Ubicación de un Punto ---")
  x = float(input("Ingresa la coordenada X: "))
  y = float(input("Ingresa la coordenada Y: "))

  if x == 0 and y == 0:
    ubicacion = "Origen (0, 0)"
  elif x == 0:
    ubicacion = "Eje Y"
  elif y == 0:
    ubicacion = "Eje X"
  elif x > 0 and y > 0:
    ubicacion = "Primer cuadrante (I)"
  elif x < 0 and y > 0:
    ubicacion = "Segundo cuadrante (II)"
  elif x < 0 and y < 0:
    ubicacion = "Tercer cuadrante (III)"
  else:  # x > 0 y y < 0
    ubicacion = "Cuarto cuadrante (IV)"

  # ---------------------------------------------------------
  # PARTE 2: Pendiente y punto medio de dos puntos adicionales
  # ---------------------------------------------------------
  print("\n--- 2. Análisis de la Recta (Dos puntos adicionales) ---")
  x1 = float(input("Ingresa X1 (Punto A): "))
  y1 = float(input("Ingresa Y1 (Punto A): "))
  x2 = float(input("Ingresa X2 (Punto B): "))
  y2 = float(input("Ingresa Y2 (Punto B): "))

  # Calcular el punto medio
  pm_x = (x1 + x2) / 2
  pm_y = (y1 + y2) / 2

  # Calcular pendiente y tipo de recta (evitando división entre cero)
  if x2 - x1 == 0:
    pendiente_texto = "Indefinida"
    tipo_recta = "Vertical"
  else:
    pendiente = (y2 - y1) / (x2 - x1)
    pendiente_texto = f"{pendiente:.2f}"

    if pendiente > 0:
      tipo_recta = "Creciente"
    elif pendiente < 0:
      tipo_recta = "Decreciente"
    else:  # pendiente == 0
      tipo_recta = "Horizontal"

  # ---------------------------------------------------------
  # PARTE 3: Mostrar todos los resultados
  # ---------------------------------------------------------
  print("\n================ RESULTADOS ================")
  print(f"• Ubicación del punto ({x}, {y}): {ubicacion}")
  print(f"• Pendiente de la recta: {pendiente_texto}")
  print(f"• Tipo de recta: {tipo_recta}")
  print(f"• Punto medio entre A y B: ({pm_x}, {pm_y})")
  input("Presiona Enter para continuar...")

# ==========================================================
# CONVERSIÓN DE UNIDADES
# ==========================================================

def conversion_unidades():
    print("=== 8. CONVERSIÓN DE UNIDADES ===")
    opcion = input("1. Longitud (mm, cm, m, km)\n2. Ángulos (Grados <-> Radianes)\nElige una categoría (1 o 2): ")
    if opcion == "1":
        factores = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0}
        print("Unidades disponibles: mm, cm, m, km")
        origen = input("Unidad de origen: ").lower().strip()
        destino = input("Unidad de destino: ").lower().strip()
        if origen in factores and destino in factores:
            valor = float(input(f"Ingresa el valor en {origen}: "))
            en_metros = valor * factores[origen]
            resultado = en_metros / factores[destino]
            print(f"Resultado: {valor} {origen} = {resultado:g} {destino}")
        else:
            print("Error: Unidad no válida. Usa mm, cm, m o km.")
    elif opcion == "2":
        sub_opcion = input("1. Grados a Radianes\n2. Radianes a Grados\nElige una opción (1 o 2): ")
        if sub_opcion == "1":
            grados = float(input("Ingresa los grados: "))
            radianes = math.radians(grados)
            print(f"Resultado: {grados}° = {radianes:.4f} rad")
        elif sub_opcion == "2":
            radianes = float(input("Ingresa los radianes: "))
            grados = math.degrees(radianes)
            print(f"Resultado: {radianes} rad = {grados:.4f}°")
        else:
            print("Error: Opción de ángulo no válida.")
    else:
        print("Error: Categoría no válida.")

def analisis_geometrico():
  while True:
    opcion = geometricas(), solidos()

    if opcion == "6":
      print("Regresando al menú principal...")
      break

    # ---------------------------------------------------------
    # 1. TRIÁNGULO (Validación de desigualdad triangular y ángulos)
    # ---------------------------------------------------------
    elif opcion == "1":
      a = float(input("Ingresa el lado A: "))
      b = float(input("Ingresa el lado B: "))
      c = float(input("Ingresa el lado C: "))

      # Validación 1: Dimensiones positivas
      if a <= 0 or b <= 0 or c <= 0:
        print(
            "\n❌ ERROR GEOMÉTRICO: Todos los lados deben ser mayores a cero."
        )
        continue

      # Validación 2: Desigualdad triangular (la suma de dos lados debe ser mayor al tercero)
      if not (a + b > c and a + c > b and b + c > a):
        print(
            "\n❌ ERROR GEOMÉTRICO: Los lados no pueden formar un triángulo"
            " cerrado."
        )
        continue

      # Cálculos
      perimetro = a + b + c
      s = perimetro / 2  # Semiperímetro
      area = math.sqrt(s * (s - a) * (s - b) * (s - c))  # Fórmula de Herón

      # Ángulos internos usando la Ley de Cosenos
      ang_a = math.degrees(math.acos((b**2 + c**2 - a**2) / (2 * b * c)))
      ang_b = math.degrees(math.acos((a**2 + c**2 - b**2) / (2 * a * c)))
      ang_c = 180.0 - (ang_a + ang_b)

      # Informe
      print("\n--- INFORME: TRIÁNGULO ---")
      print(f"• Dimensiones: Lados {a}, {b}, {c}")
      print(f"• Perímetro: {perimetro:.2f}")
      print(f"• Área: {area:.2f}")
      print(f"• Volumen: No aplica (figura 2D)")
      print(
          f"• Ángulos internos: A={ang_a:.2f}°, B={ang_b:.2f}°, C={ang_c:.2f}°"
      )

    # ---------------------------------------------------------
    # 2. RECTÁNGULO / CUADRADO
    # ---------------------------------------------------------
    elif opcion == "2":
      base = float(input("Ingresa la base: "))
      altura = float(input("Ingresa la altura: "))

      if base <= 0 or altura <= 0:
        print(
            "\n❌ ERROR GEOMÉTRICO: La base y la altura deben ser mayores a"
            " cero."
        )
        continue

      tipo = "Cuadrado" if base == altura else "Rectángulo"
      area = base * altura
      perimetro = 2 * (base + altura)

      print(f"\n--- INFORME: {tipo.upper()} ---")
      print(f"• Dimensiones: Base = {base}, Altura = {altura}")
      print(f"• Perímetro: {perimetro:.2f}")
      print(f"• Área: {area:.2f}")
      print(f"• Volumen: No aplica (figura 2D)")
      print(f"• Ángulos internos: 4 ángulos rectos de 90° (Suma: 360°)")

    # ---------------------------------------------------------
    # 3. CÍRCULO
    # ---------------------------------------------------------
    elif opcion == "3":
      radio = float(input("Ingresa el radio: "))

      if radio <= 0:
        print("\n❌ ERROR GEOMÉTRICO: El radio debe ser mayor a cero.")
        continue

      diametro = 2 * radio
      perimetro = 2 * math.pi * radio
      area = math.pi * (radio**2)

      print("\n--- INFORME: CÍRCULO ---")
      print(f"• Dimensiones: Radio = {radio}, Diámetro = {diametro}")
      print(f"• Perímetro (Circunferencia): {perimetro:.2f}")
      print(f"• Área: {area:.2f}")
      print(f"• Volumen: No aplica (figura 2D)")
      print(f"• Ángulos: 360° (ángulo central completo)")

    # ---------------------------------------------------------
    # 4. ESFERA (3D)
    # ---------------------------------------------------------
    elif opcion == "4":
      radio = float(input("Ingresa el radio de la esfera: "))

      if radio <= 0:
        print("\n❌ ERROR GEOMÉTRICO: El radio debe ser mayor a cero.")
        continue

      area_superficial = 4 * math.pi * (radio**2)
      volumen = (4 / 3) * math.pi * (radio**3)

      print("\n--- INFORME: ESFERA ---")
      print(f"• Dimensiones: Radio = {radio}, Diámetro = {2 * radio}")
      print(f"• Perímetro: No aplica (cuerpo 3D)")
      print(f"• Área superficial: {area_superficial:.2f}")
      print(f"• Volumen: {volumen:.2f}")
      print(f"• Ángulos: No aplica (superficie curva continua)")

    # ---------------------------------------------------------
    # 5. CILINDRO (3D)
    # ---------------------------------------------------------
    elif opcion == "5":
      radio = float(input("Ingresa el radio de la base: "))
      altura = float(input("Ingresa la altura del cilindro: "))

      if radio <= 0 or altura <= 0:
        print(
            "\n❌ ERROR GEOMÉTRICO: El radio y la altura deben ser mayores a"
            " cero."
        )
        continue

      area_total = 2 * math.pi * radio * (radio + altura)
      volumen = math.pi * (radio**2) * altura

      print("\n--- INFORME: CILINDRO ---")
      print(f"• Dimensiones: Radio = {radio}, Altura = {altura}")
      print(f"• Perímetro de la base: {2 * math.pi * radio:.2f}")
      print(f"• Área superficial total: {area_total:.2f}")
      print(f"• Volumen: {volumen:.2f}")
      print(f"• Ángulos: 90° entre las bases circulares y la cara lateral")

    else:
      print("\n⚠️ Opción no válida. Elige un número del 1 al 6.")

# ==========================================================
# MENÚ PRINCIPAL CON TKINTER
# ==========================================================

mostrar_seccion("Inicio")
ventana.mainloop()