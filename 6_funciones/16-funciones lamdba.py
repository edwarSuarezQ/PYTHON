#"las lamdba funcion son:
# son fucionesa anonimas que se utilizan para realizar operaciones
# rapidas y pequeñas. Son utiles cunado se necesitan funciones temporales
# o de orden superior"

#lambda estudiante:estudiante[1]

lista_estudiante = [
    ('Juan', 90,),
    ("edwar",99),
    ("pepe", 60),
    ("luis", 75),
    ("maria",80)
]

lista_ordenado = sorted(lista_estudiante,key=lambda x:x[1])
print(lista_ordenado)
lista_ordenado = sorted(lista_estudiante,key=lambda x:x[1],reverse=True)
print(lista_ordenado)

"""
def retornar_notas(estudiante):
    return estudiante[1]

lista_estudiante = [
    ('Juan', 90,),
    ("edwar",99),
    ("pepe", 60),
    ("luis", 75),
    ("maria",80)
]

lista_ordenado = sorted(lista_estudiante,key=retornar_notas)
print(lista_ordenado)
lista_ordenado = sorted(lista_estudiante,key=retornar_notas,reverse=True)
print(lista_ordenado)
"""
