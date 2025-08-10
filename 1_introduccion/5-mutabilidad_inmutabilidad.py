#los bool, float, string los numeros son inmutables

#lista mutables
lista_estudiantes = ["edwar","calos","maria"]

lista_estudiantes_nuevos = lista_estudiantes

print(lista_estudiantes_nuevos)
#['edwar', 'calos', 'maria']

lista_estudiantes_nuevos.append("pepe")
print(lista_estudiantes_nuevos)
#['edwar', 'calos', 'maria', 'pepe']

print(lista_estudiantes)
#['edwar', 'calos', 'maria', 'pepe']

#la lista original tambien cambio ya la nueva apunta a la misma referencia en memoria al momento
#de igular la lista original con la nueva : ista_estudiantes_nuevos = lista_estudiantes

print(id(lista_estudiantes))
#1352623247936

print(id(lista_estudiantes_nuevos))
#1352623247936