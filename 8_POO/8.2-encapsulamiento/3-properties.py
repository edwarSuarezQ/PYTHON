
#Los propertys : som interfaces seguras para poder hacaer modificacion a un codigo

class pikachu:

    __tipo = "electrico" 

    def __init__(self,nombre, nivel, salud,amperaje_max,voltaje_max,color):
        self.nombre = nombre
        self.__nivel = nivel
        self.__salud = salud
        self.__amperaje_max = amperaje_max
        self.__voltaje_max = voltaje_max
        self.color = color
#nota: nombre y color al ser publicas no es necesario ponerle gett ni sett
    def atacar(self):
        print(f"ataca y genera un daño de {self.__nivel/4}")

    @property #otra forma de hacer los getters
    def tipo(self):
        return self.__tipo
    
    @tipo.setter
    def tipo(self, tipo):
        self.__tipo = tipo

    @property
    def nivel(self):
        return self.__nivel
    
    @nivel.setter
    def nivel(self,nivel):
        self.__nivel = nivel

    @property
    def salud(self):
        return self.__salud
    
    @salud.setter
    def salud(self,salud):
        self.__salud = salud

    @property
    def amperaje_max(self):
        return self.__amperaje_max
    
    @amperaje_max.setter
    def amperaje_max(self,amperaje_max):
        self.__amperaje_max = amperaje_max

    @property
    def voltaje_max(self):
        return self.__voltaje_max
    
    @voltaje_max.setter
    def voltaje_max(self, voltaje_max):
        self.__voltaje_max = voltaje_max
        

pikachu_1 = pikachu("pika", 99,100,8,9,"amarillo")
pikachu_1.salud = 500
#salud_actual = pikachu_1.get__salud()

print(f"el pikachu llamado {pikachu_1.nombre} tiene una salud de : {pikachu_1.salud}")
pikachu_1.atacar()



"""def set_salud(self,salud):
        if salud > 0 and salud < 5000:
            self.__salud = salud
        else:
            print("no se puede poner un valor negativo o mayor a 5000")
    
    def get__salud(self):
        return self.__salud
        
  print(f"el pikachu llamado {pikachu_1.nombre} tiene una salud de : {pikachu_1.get__salud()}")      
        """