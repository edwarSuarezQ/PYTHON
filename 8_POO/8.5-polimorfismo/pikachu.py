
#from pokemon import Pokemon pikachu ya no heredara de pokemon sini de  tipo electrico
from tipoElectrico import TipoElectrico

class Pikachu(TipoElectrico):

    def __init__(self,nombre, nivel, salud,amperaje_max,voltaje_max,color,logtud_cola):
        super().__init__(nombre = nombre, nivel= nivel,salud= salud,color= color,
                         amperaje_max = amperaje_max,
                         voltaje_max = voltaje_max) #con keyword argument    
        
        self.__logtud_cola = None

        self.logtud_cola = logtud_cola 
        
    @property
    def logtud_cola(self):
        return self.__logtud_cola
    
    @logtud_cola.setter
    def logtud_cola(self,logtud_cola):
        if logtud_cola > 0:
            self.__logtud_cola = logtud_cola
        else:
            print("La longitud no puede ser negativa")


    def atacar_cola_hierro(self):
        print(f"Ataca con cola de hierro y genera {self.logtud_cola/0.5}")


if __name__ == "__main__":
    pikachu_1 = Pikachu("pika", 99,100,8,9,"amarillo",9)
    pikachu_1.salud = 50
    print(f"el pikachu llamado {pikachu_1.nombre} tiene una salud de : {pikachu_1.salud}")
    pikachu_1.atacar()
    pikachu_1.atacar_cola_hierro()


"""
   @property
    def nivel(self):
        return self._Pokemon__nivel
    
    @nivel.setter
    def nivel(self,nivel):
        self._Pokemon__nivel = nivel

    @property
    def salud(self):
        return self._Pokemon__salud
    
    @salud.setter
    def salud(self,salud):
        self._Pokemon__salud = salud
"""