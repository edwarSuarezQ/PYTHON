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


numero1 = int(input("Ingrese el valor del primer numero: "))
numero2 = int(input("ingrese el valor del segundo numero: "))

sumar(numero1,numero2)
resta(numero1,numero2)
multiplicacion(numero1,numero2)
divicion(numero1,numero2)
