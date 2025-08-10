from abc import ABC,abstractmethod

class Pokemon(ABC):
    def __init__(self,nombre,nivel,salud,color):
        self.nombre = nombre
        self.__nivel = None #valor por defecto 
        self.__salud = None
        self.color = color

        #accedemos a las propiedades(@property y @variable.setter) definidos para que nos valide las logicas
        self.salud = salud
        self.nivel = nivel

    @property
    def nivel(self):
        return self.__nivel
    
    @nivel.setter
    def nivel(self,nivel):
        if nivel > 0 and nivel <= 1000 :
            self.__nivel = nivel
        else:
            print("El nivel debe no ser ser negativo",
                  "El nivel debe ser menor a 1000")

    @property
    def salud(self):
        return self.__salud
    
    @salud.setter
    def salud(self,salud):
        if salud > 0 and salud <= 100 :
            self.__salud = salud
        else:
           print("La salud debe no ser ser negativo",
                  "La salud debe ser menor a 100")
           
    @abstractmethod
    def atacar(self):
        pass