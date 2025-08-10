import turtle
#vamos a crear un cuadro , primero:

#creamos ventana
ventana = turtle.Screen()
#le damos color
ventana.bgcolor("white")

#cramos un objeto y lo almacenamos en ;(tortuga) en la ventana
tortuga = turtle.Turtle()
#le damos velocidad
tortuga.speed(1)

"""#avanzamos 100 espacios hacia el frente :
tortuga.forward(100)
#damos un giro de 90 grados hacia la derecha:
tortuga.right(90)
tortuga.forward(100)
tortuga.right(90)
tortuga.forward(100)
tortuga.right(90)
tortuga.forward(100)
tortuga.right(90)"""""

for _ in range(4):
    tortuga.forward(100)
    tortuga.right(90)

ventana.exitonclick()