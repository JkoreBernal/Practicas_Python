import turtle

t = turtle.Turtle()

class FiguraGeometrica:

    def __init__(self, nombre):
        self.nombre = nombre

    def dibujar(self, tortuga):
        pass


class Cuadrado(FiguraGeometrica):

    def __init__(self, lado):
        super().__init__("Cuadrado")
        self.lado = lado

    def dibujar(self, tortuga):
        tortuga.reset()
        tortuga.pensize(3)

        for _ in range(4):
            tortuga.forward(self.lado * 20)
            tortuga.left(90)


class Rectangulo(FiguraGeometrica):

    def __init__(self, base, altura):
        super().__init__("Rectángulo")
        self.base = base
        self.altura = altura

    def dibujar(self, tortuga):
        tortuga.reset()
        tortuga.pensize(3)

        for _ in range(2):
            tortuga.forward(self.base * 20)
            tortuga.left(90)
            tortuga.forward(self.altura * 20)
            tortuga.left(90)


mi_rectangulo = Rectangulo(10, 5)

print(mi_rectangulo.nombre)
print(mi_rectangulo.base)
print(mi_rectangulo.altura)
mi_rectangulo.dibujar(t)
turtle.done()