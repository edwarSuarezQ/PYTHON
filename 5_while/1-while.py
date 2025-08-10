nombre = ""
correo = ""
mensaje = ""

condicion = "SI"

while condicion == "SI":
    print("Ingrese sus datos: ")
    nombre = input("Nombre: ")
    correo = input("correo electronico: ")
    mensaje = input("Mensaje: ")

    print(f"""
    nombre: {nombre}
    Destinatario: {correo}
    mensaje: {mensaje}
    """)

    condicion = input("Desea continuar?: ")