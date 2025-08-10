from pokemon import Pokemon

class TipoFuego(Pokemon):

    __tipo = "Fuego"

    def __init__(self,nombre,nivel,salud,llamarada_max,color):
        super().__init__(nombre=nombre, nivel=nivel, salud=salud, color=color)
        self.__llamarada_max = None

        self.llamarada_max = llamarada_max

    @property
    def llamarada_max(self):
        return self.__llamarada_max
    
    @llamarada_max.setter
    def llamarada_max(self,llamarada_max):
        if llamarada_max > 0 :
            self.__llamarada_max = llamarada_max
        else:
            print("La llamarada maxima debe ser mayor a 0")

    def atacar(self):
        print(f"Ataca con llamrada y genera {self.llamarada_max * 0.5} de daño")