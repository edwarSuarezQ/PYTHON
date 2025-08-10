def sumar(n1,n2):
    r = n1 + n2
    print(f"la suma entre {n1} y {n2} es: {r}")

def resta(n1,n2):
    r = n1 - n2
    print(f"la resta entre {n1} y {n2} es: {r}")

def multiplicacion(n1,n2):
    r = n1 * n2
    print(f"la multiplicacion entre {n1} y {n2} es: {r}")

def divicion(n1,n2):
    r = n1 / n2
    print(f"la divicion entre {n1} y {n2} es: {r}")

continuar = True

while continuar:
    numero1 = int(input("Ingrese el valor del primer numero: "))
    numero2 = int(input("ingrese el valor del segundo numero: "))

    operacion = int(input("Que operacion desea realizar?:\
                  \n1.suma\
                  \n2.resta\
                  \n3.multiplicacion\
                  \n4.division\
                  \nopcion:"))

    if operacion == 1:
       sumar(numero1,numero2)
    elif operacion == 2:
        resta(numero1,numero2)
    elif operacion == 2:
        multiplicacion(numero1,numero2)
    elif operacion == 4:
        divicion(numero1,numero2)
    else:
        print("Operacion no valida")

    desea_coninuar = input("Desaea continuar? s/n: ")

    if desea_coninuar == "n" or desea_coninuar == "N":
        continuar = False
    elif desea_coninuar == "s" or desea_coninuar == "S":
        continuar = True
    else:
        print("opcion no valida")
        break



