#las listas son una estructura de datos que permite almacenar datos homogeneos(del mismo tipo) en
#una secuencia de objetos de manera secuencial

lista_numeros = [1,2,3,4,5]
lista_nombres = ["Edwar","jhon","estarossa"]
lista_bool = [True,False,False]

#las listas son mutables
lista_numeros[2] = 100
print(lista_numeros)

#para convertir una tupla en una lista
tupla_numeros =(3,2,1)
lista_numeros = list(tupla_numeros)
#lista_numeros = list((3,2,1))
print(type(lista_numeros))

#append
print("append:")
lista_num =[1,2,3,4]
lista_num.append(5)
lista_num.append(5)
lista_num.append(6)
print(lista_num)
print("")

#count
print("count:")
print(lista_num.count(5))
print("")

#extend
print("extend:")
lista_extend = [99,100]
lista_num.extend(lista_extend)
print(lista_num)
print("")

#index si no encuentra el elemento, devuelve un error
print("index:")
print(lista_num.index(99))
print("")

#insert
print("insert:")
lista_num.insert(2,5000)
print(lista_num)
print("")

#pop si no se especifica el indice, se elimina el ultimo elemento
print("pop:")
print(lista_num.pop(6))
print(lista_num)
print("")

#remove
print("remove:")
lista_num.remove(100)
print(lista_num)
print("")

#reverse
print("reverse:")
print(lista_num)
lista_num.reverse()
print(lista_num)
print("")

#clear
print("clear:")
print(lista_num)
lista_num.clear()
print(lista_num)

#sort
print("sort:")
lista_desorden = [5,99,88,0,4,1,66,7,77,]
print(lista_desorden)
lista_desorden.sort()
print(lista_desorden)