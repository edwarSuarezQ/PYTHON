#los **kwargs:
#es un diccionario que recibe los argumentos que no se han definido en la
#funcion, es decir, los argumentos que no se han definido en la funcion
#son los que se pasan con el nombre de la variable y el valor que se le
#asigne, por ejemplo: **kwargs = {'nombre': 'Juan', 'edad':
#25, 'ciudad': 'Bogota'}.
#los **kwargs se pueden utilizar en las funciones para que reciban
#argumentos que no se han definido en la funcion, por ejemplo:

def conectar_BD(**kwasrgs):
    #print(type(kwasrgs))
    #print(kwasrgs)
    nombre = kwasrgs.get("nombre_bd", "default")#va a estraer el nombre_bd, sino lo encuentra le pondra defaul
    #nombre = kwasrgs["nombre_bd"]
    user = kwasrgs["usuario"]
    password = kwasrgs["password"]
    port = kwasrgs["post"]
    dir_bd = ["dir_bd"]
    print(f"Conectando a la base de datos: {nombre}")
    print(f"login with: {user} - {password}")


conectar_BD(
    #nombre_bd ="generico",
    usuario = "root",
    password = "1234",
    post = 5002,
    dir_bd = "10.25.47.3",
    query = "SELECT * FROM tables"
)