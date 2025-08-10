#iterable unpaking es:

def imprimi_nombre(primer_nombre, segundo_nombre,
                   primer_apellido, segundo_apellido):
    
    print(f"hola {primer_nombre} {segundo_nombre}" \
          f" {primer_apellido} {segundo_apellido}"\
            " bienvenido")
    
tupla_estudiante = ["jhon","Edwar","Suarez","Quiñonez"]

imprimi_nombre(*tupla_estudiante)