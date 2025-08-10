#las tuplas son una estrutura de datos inmutables que permite almacenar
#una secuencia de objetos y acceder a ellas por medio de un indice
# por ejemplo:
tupla = (1,False,"Edwar",0.145)
print(type(tupla))

print(tupla[0])

#las tuplas son inmutables, no se pueden modificar porque no permiten la asignacion de itens
#tupla[3] = True

#una de la caracteriscas de es que se puede retornar mas de un elemento en una funcion
#por ejemplo:
def retornar_estudiante():
    return "Edwar",19,99

tupla_estudiante = retornar_estudiante()
print(tupla_estudiante)

#o tambie por variable:
nombre_estudianta = tupla_estudiante[0]
edad_est = tupla_estudiante[1]
promedio_est = tupla_estudiante[2]

#una forma mas facil de hacer lo eanterior es:
nombre_estudianta,edad_est,promedio_est = retornar_estudiante()

print(nombre_estudianta)
print(edad_est)
print(promedio_est)

#one-line swapping
variable_1 = 1.0
variable_2 = 2.0

#no es optimo hacer esto:
#variable_temp = variable_1
#variable_1 = variable_2
#variable_2 = variable_temp
#print(variable_1,variable_2)

#es mejor asi:
variable_1, variable_2 = (variable_2,variable_1)
print(variable_1,variable_2)