#los sorted:
#los sorted() son una función que ordena los elementos de una lista de forma ascendente

estudiantes = [
    ("juan",19,90,"12333"),
    ("maria",18,80,"12344"),
    ("pedro",20,70,"12355"),
    ("luis",21,95,"12366"),
    ("jose",25,85,"12377")
]

lista_edades = list(sorted(estudiantes,key=lambda x: x[1]))
print(lista_edades)
lista_edades = list(sorted(estudiantes,key=lambda x: x[1], reverse=True))
print(lista_edades)