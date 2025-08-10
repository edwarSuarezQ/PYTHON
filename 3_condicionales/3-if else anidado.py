#Desarrole un scrip que le peda la edad y la altura a el usuario
#si la persona es mayor de edad puede participar
#pero la persona debe medir mas de 170
#si la persona no mide 170 prodra participar si es mayor de 25
#y la altura es mayor a 165

#asi no esta bien ya que debe ser un dato de tipo entero:
#edad = input("ingrese su edad: ")
#print(type(edad))

#para convertir a entero lo tenemos que castiar asi:
edad = int(input("Ingrese su edad: "))
altura = int(input("Ingrese su altura: "))

if edad >= 18:
    if (altura >= 170) or (edad >= 25 and altura >= 165):
        print("Puedes participrar en el equipo")
    else:
        print("No cumples con los requisitos para ingresar en el equipo")
else:
    print("no cumples con la edad minima para ingresar")