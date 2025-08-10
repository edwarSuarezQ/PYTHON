
def calcular_precio(*args, **kwargs):
    precioT = sum(args)
    descuento = kwargs.get("descuento",0)
    impuesto = kwargs.get("impuesto",0)

    precioT -= precioT * descuento
    precioT += precioT * impuesto

    return precioT

tupla_productos = [100,99,10]
diccionario_opc = {
    "descuento" : 0.2, 
    "impuesto" : 0.1
}

precioF = calcular_precio(*tupla_productos,**diccionario_opc)
print(precioF)