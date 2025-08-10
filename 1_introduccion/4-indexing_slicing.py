#indexin: se refiere a la capacidad de acceder a elementos especificos o caracteres de una cadena
cadena = "hola, mundo!"

#print(cadena[0])
#print(cadena[-1])# cuando se cambia el sentido

#slicing: permite extraer candemas mas grandes de la cadena original
#print(cadena[:])

#print(cadena[0:4])
#print(cadena[:4]) #si no se expeicifica en el inicio se asume que es desde el inicio

#print(cadena[6:11])
#print(cadena[6:]) #si no se especifica desde hasta donde se va a extraer se extrae hasta el final

#print(cadena[-11:-6])
#print(cadena[::-1])

#print(cadena[::2])#para imprimir de dos en dos

#telefo = "4-5-6-3-2-4-7-9"
#print(telefo[::2])

telefo = "-4-5-6-3-2-4-7-9"
print(telefo[1::2])