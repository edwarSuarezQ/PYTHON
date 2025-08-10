
def calcular_precio(nombre_produc, cantidad, precio_u, descuento=0):
    precio_f = (cantidad * precio_u) * (1-descuento)
    return nombre_produc,cantidad,precio_f
    
compra_final = calcular_precio("camisa",3,4)
print(compra_final)

nombre,cantidad,precio = calcular_precio("camisa",3,4)
print(nombre)
print(cantidad)
print(precio)

print(type(compra_final))
print(type(nombre))