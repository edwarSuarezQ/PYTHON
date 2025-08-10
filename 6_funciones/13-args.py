#los *args:
#es una forma de pasar un numero indefinido de argumentos a una funcion
#es una tupla

def sumar(*argr):
    r = 0
    for i in argr:
        r += i
    return r
    #print(type(argr))
   # return sum(argr)

resultado = sumar(2,3,4,6,7)
print(resultado)