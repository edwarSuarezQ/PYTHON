#scope globa:son cualquier tipo de variable que hayan sido definidas
#afuera de una funcion

nombre = "Edwar"

def imprimir_nombre():
    global nombre
    nombre = "Edgar"
    print(f"hola como estas {nombre}")

imprimir_nombre()
print(f"este es {nombre}")

#scope local:
#son las variables que se definen dentro de una funcion

def imprimir_local():
    local = "juan"
    print(f"hola {local} como estas")

imprimir_local()
#print(f"este es {local}")


#scopes englosing:
#son las variables que se definen dentro de una funcion
#y se pueden acceder desde afuera de la funcion

def imprimir():
    local_nombre = "jhon"
    local_edad = 27
    print(f"hola {local_nombre} como estas")
    def imprimir_edad():
        nonlocal local_edad
        local_edad = 30
        print(f"tu edad es {local_edad}")
    imprimir_edad()
    print(f"tu edad es {local_edad}")

imprimir()