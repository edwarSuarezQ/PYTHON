from pokemon import Pokemon

class TipoElectrico(Pokemon):

    __tipo = "electrico" 

    def __init__(self,nombre, nivel, salud,amperaje_max,voltaje_max,color):
        super().__init__(nombre= nombre, nivel= nivel, salud= salud, color=color)
        self.__amperaje_max = None
        self.__voltaje_max = None

        self.amperaje_max = amperaje_max # acediendo a las propiedades(property y settes)
        self.voltaje_max = voltaje_max


    @property #otra forma de hacer los getters
    def amperaje_max(self):
        return self.__amperaje_max
    
    @amperaje_max.setter
    def amperaje_max(self,amperaje_max):
        if amperaje_max > 0:
            self.__amperaje_max = amperaje_max
        else:
            print("El amperaje maximo debe ser mayor a 0")

    @property
    def voltaje_max(self):
        return self.__voltaje_max
    
    @voltaje_max.setter
    def voltaje_max(self, voltaje_max):
        if voltaje_max > 0:
            self.__voltaje_max = voltaje_max
        else:
            print("El voltaje maximo debe ser mayor a 0")

    def atacar(self):
        print(f"Ataca con impqactrueno y genera un daño de {(self.voltaje_max + self.amperaje_max)/4} de daño")