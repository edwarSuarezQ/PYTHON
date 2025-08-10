#"la funcion map es:
# se utiliza para aplicar una funcion a todos los elementos de
# una o mas secuencias, como listas, tuplas o iterables similares.
# toma dos principales: la funcion que se aplicara y una o mas
# secuencias de datos sobre la que se aplicara la funcion"

#str : el objeto de mayor ordrn gerarquico se los string

lista_nombre = ["jhon","edwar","suarez","quiñonez"]

lista_mayuslas = map(str.upper,lista_nombre)
print(lista_mayuslas)
lista_mayuslas = list(map(str.upper,lista_nombre))
print(lista_mayuslas)

lista_frutas = ["banano","uva","fresa"]
sufix = "_fruta"
lista_sufix = list(map(lambda x:x+sufix,lista_frutas))
print(lista_sufix)