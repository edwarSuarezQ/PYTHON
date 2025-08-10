#declaracion
#mi_set ={1,2,3,4,5}
#print(mi_set)

#otra forma es:
"""mi_set = set()
mi_set.add(1)
mi_set.add(2)
mi_set.add(3)
mi_set.add(4)
print(mi_set)"""

#los sets no permiten datos repetidos
lista_repetida = [1,1,2,3,4,4,5,6,7,8,9,9,10]
mi_set = set(lista_repetida)
print(mi_set)

pertenece = 3 in mi_set
#pertenece = 3 in lista_repetida
print(pertenece)

#si un elemento es hashable quiere decir que va a tener un valor unico que no
#va a cambiar desdensu creacion hasta el final

frutas = {"manzana","banano","uvas","pera"}

"""hash('manzana') 
-2125301643868057147
hash('uvas')
-6434225074051645614"""