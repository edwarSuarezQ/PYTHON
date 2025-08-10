#con los keyword argument podemos:
#vamos a poder pasar esos valores o argumetos
#en un diferente orden siempre y cuando definiendo su clave


def imprimi_nombre(primer_nombre, segundo_nombre,
                   primer_apellido, segundo_apellido):
    
    print(f"hola {primer_nombre} {segundo_nombre}" \
          f" {primer_apellido} {segundo_apellido}"\
            " bienvenido")

#posicional argument   
imprimi_nombre("Edwar","Jhon","Suarez","Quiñonez")
#keyword argument
imprimi_nombre(segundo_apellido="Quiñonez",primer_nombre="Jhon",
               primer_apellido="Suarez", segundo_nombre="Edwar")




