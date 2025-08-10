import random
import turtle

ventana = turtle.Screen()
ventana.title("Carrera de caracolores")
ventana.bgcolor("lightblue")
ventana.setup(width=800 , height=600)

caracol1 = turtle.Turtle()
caracol1.shape("turtle")
caracol1.color("red")
caracol1.penup()
caracol1.goto(-300,100)

caracol2 = turtle.Turtle()
caracol2.shape("turtle")
caracol2.color("blue")
caracol2.penup()
caracol2.goto(-300,0)

meta = 300

while True:
    avance_caracol1 = random.randint(1,50)
    avance_caracol2 = random.randint(1,50)

    #caracol1 += avance_caracol1 // como caracol ahora es un objeto de tipo turtle no le podemos sumar enteros
    #caracol2 += avance_caracol2

    caracol1.forward(avance_caracol1)
    caracol2.forward(avance_caracol2)

    print(f"el caracol 1 avanzo {avance_caracol1}, para un total de {caracol1.xcor()}")
    print(f"el caracol 2 avanzo {avance_caracol2}, para un total de {caracol2.xcor()}")
    print("-------------------------------------------")

    if caracol1.xcor() >= meta or caracol2.xcor() >= meta:
        break

if caracol1.xcor() > caracol2.xcor():
    print("el caracol 1 gano")
elif caracol2.xcor() > caracol1.xcor():
    print("el caracol 2 gano")
else:
    print("empate")

ventana.exitonclick()