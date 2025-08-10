#"las clases: son un tiplo de plantillas o protipos para crear objetos.
# los objetos son instancias especificas de una clase"
# las clases son como los molde de plastico para crear objetos


#"los atributos: existen dos clases de atributos:"
  #" atributos de clase: son los atributos que van a ser compartidos pos todo los objetos
  # que se creen apartir de una clase."
  # atributos de instancia: son los atributos propios de un objeto.

#"para declarar cada uno de los atributos que van a ser 
    # unicos entre  de las instancias de las clases se utiliza inicializadores: __init__"
class pikachu:
    tipo = "electrico" #variable de clase

    """def __init__(self):
        self.nombre = "pikachu"
        self.tipo = "electrico"
        self.nivel = 10
        self.salud = 50"""
    
    #mejor forma:
    def __init__(self,nombre, nivel, salud):#variables de isntasncia
        self.nombre = nombre
        self.nivel = nivel
        self.salud = salud
    
pikachu_1 =  pikachu("pika",99,100)
pikachu_2 =  pikachu("pika2",99,100)
print(pikachu_1.nombre)