#return:
#en python las funciones que no tienen una declaracion explicita
#de returno o aquellas que treminan sin una instrucion return
#retornan None por defecto


"""
def sumar(n1,n2):
    r = n1 + n2
    print(f"la suma entre {n1} y {n2} es: {r}")

resutado = sumar(3,3)
print(f"el resutado es {resutado}")

la suma entre 3 y 3 es: 6
el resutado es None
"""


def sumar(n1,n2):
    resultado = n1 + n2
    return resultado

r = sumar(3,3)
rFinal = r * 2
print(f"el resultdo es {r}")
print(f"el resultdo final es {rFinal}")
