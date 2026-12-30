import math
import turtle


def pedir_medida(mensaje, minimo=0, maximo=250, solo_enteros=False):
    while True:
        entrada = input(mensaje).strip()
        try:
            valor = int(entrada) if solo_enteros else float(entrada)
            if minimo < valor <= maximo:
                return valor
            print(
                f"El número debe ser mayor a {minimo} y máximo {maximo} para que"
                " quepa bien en pantalla."
            )
        except ValueError:
            if solo_enteros:
                print("Solo se aceptan números enteros (sin decimales ni letras).")
            else:
                print("Solo se aceptan números (no letras ni símbolos).")


def estrella_seis_puntas():
    pantalla = turtle.Screen()
    t = turtle.Turtle()
    t.color("blue")
    t.pensize(2)
    t.speed(4)

    while True:
        lado = pedir_medida("Proporciona la medida del lado: ", maximo=250)
        altura = lado * math.sqrt(3) / 2

        t.clear()

        # Triángulo 1 (apuntando hacia arriba), centrado en (0, 0)
        t.penup()
        t.goto(-lado / 2, -altura / 3)
        t.setheading(0)
        t.pendown()
        for _ in range(3):
            t.forward(lado)
            t.left(120)

        # Triángulo 2 (apuntando hacia abajo), centrado en (0, 0)
        t.penup()
        t.goto(-lado / 2, altura / 3)
        t.setheading(0)
        t.pendown()
        for _ in range(3):
            t.forward(lado)
            t.right(120)

        t.hideturtle()

        continuar = input("¿Quieres dibujar otra estrella? (s/n): ").strip().lower()
        if continuar != "s":
            break

    pantalla.bye()


estrella_seis_puntas()