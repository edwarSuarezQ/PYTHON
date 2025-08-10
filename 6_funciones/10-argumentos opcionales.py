#si se quiere declarar un argumento que es opcional
#se le pondra un valor por defecto

def calcular_precio(nombre_produc, cantidad, precio_u, descuento=0):
    precio_f = (cantidad * precio_u) * (1-descuento)
    print(f"el precio final para el producto {nombre_produc} es de {precio_f}")

calcular_precio(("camisa"),(3),(4),(0.20))
