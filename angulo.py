
    
def angulo():
    if tipo_triangulo == "2":
      while True:
        angulos = []
        contador = 1

        while contador <= 3:
          angulo = pedir_medida(
              f"Proporciona el ángulo {contador} (solo enteros): ",
              maximo=178,
              solo_enteros=True,
          )
          angulos.append(angulo)
          contador += 1

        ang1, ang2, ang3 = angulos[0], angulos[1], angulos[2]

        if (ang1 > 0 and ang2 > 0 and ang3 > 0) and (ang1 + ang2 + ang3 == 180):
          if ang1 == 90 or ang2 == 90 or ang3 == 90:
            clasificacion = "Triángulo Rectángulo"
          elif ang1 > 90 or ang2 > 90 or ang3 > 90:
            clasificacion = "Triángulo Obtusángulo"
          else:
            clasificacion = "Triángulo Acutángulo"

          mostrar_propiedades(3, 3, 3, clasificacion, "No aplica (solo angulos)")

          base = 200
          lado_b = (
              base * math.sin(math.radians(ang1)) / math.sin(math.radians(ang3))
          )

          t = iniciar_lienzo()
          t.color("green")
          t.forward(base)
          t.left(180 - ang2)
          t.forward(lado_b)
          t.goto(0, 0)
          turtle.done()

          break
        else:
          print(
              "\nError: Los ángulos deben ser mayores a 0 y sumar exactamente"
              " 180°. Intenta nuevamente.\n"
          )

    else:
      print("Opción no válida, intenta de nuevo.")