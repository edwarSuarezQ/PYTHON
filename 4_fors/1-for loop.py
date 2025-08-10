#foor loop: 
#Son utilizados para iterar una secuencia como: una lista, una tupla, un set 
#cualquier objeto que este en la capacidad de retornar sus elementos uno a uno
#una vez se los esten pidiendo

lista_nombre =  ["edwar","carlos","viviana"]
tupla_notas = ("edwar",90,99,10)
set_departamentos = {"ventas","compras","redes","it"}

print("Nombre: ")
for nombre in lista_nombre:
    print(nombre)
print()

print("Notas: ")
for nota in tupla_notas:
    print(nota)
print()

print("Departamentos: ")
for departamentos in set_departamentos:
    print(departamentos)
print()