edad = int(input("ingrese su edad: "))
mensaje = ""


#if edad >= 18:
#  mensaje = "Es mayor de edad"
#else:
#    mensaje = "Es menor de edad"

mensaje = "es mayor de edad " if edad >= 18 else "es menor de edad "

print(mensaje)