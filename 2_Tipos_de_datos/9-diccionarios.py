#declarar
mi_diccionario = {
    "edwar":[70,80,90],
    "carla":[60,90,70],
    "jonas":[50,69.76] 
    }
print("agregando a el pimer diccionario:")
mi_diccionario["maria"] = [60,90,70]
print("")

print("modificando elemento del primer diccionario")
mi_diccionario["jonas"] = [70,90,70]
print(mi_diccionario["jonas"])
print("")

#dict
mi_diccionario_2 = dict(edwar = [70,80,90],
                        carla = [60,90,70],
                         jonas = [50,69.76] )

#dict vacio
mi_diccionario_3 = dict()
mi_diccionario_3["edwar"] = [70,80,90]
mi_diccionario_3["carla"] = [60,90,70]
mi_diccionario_3["jonas"] = [50,69.76]

print("Dicconario 1:")
print(mi_diccionario)
print("")

print("Diccionario 2:")
print(mi_diccionario_2)
print("")

print("Diccionario 3:")
print(mi_diccionario_3)
print("")

#para eliminar un elemento del diccionario
print("eliminarar un elemento de primer diccionario: ")
del mi_diccionario["jonas"]
print(mi_diccionario)
print("")

#keys
print("keys:")
print(mi_diccionario.keys())
print("")
#values
print("values:")
print(mi_diccionario.values())
print("")
#both
print("both:")
print(mi_diccionario.items())
print("")