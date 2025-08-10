#"los filters: se utilizan para filtrar elementos de una secuncia
# como tiplas,tuplas o cualquier otro iterable basandoce en 
# una funcion condicional que se proporciona "

number = [1,2,3,4,5,6,7,8,9,10]

lista_par = list(filter(lambda x: x % 2 == 0,number))
print(lista_par)

names = ["ana","juan","auron","pepe","segio","amelia"]
lista_A = list(filter(lambda x: x[0] == "a",names))
print(lista_A)