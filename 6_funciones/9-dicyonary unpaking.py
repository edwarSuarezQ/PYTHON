
def imprimi_nombre(primer_nombre, segundo_nombre,
                   primer_apellido, segundo_apellido):
    
    print(f"hola {primer_nombre} {segundo_nombre}" \
          f" {primer_apellido} {segundo_apellido}"\
            " bienvenido")
    
Diccionario_estu ={
    "primer_nombre": "Jhon",
    "segundo_nombre": "Edwar",
    "primer_apellido": "Suarez",
    "segundo_apellido": "Quiñonez"
}

imprimi_nombre(**Diccionario_estu)