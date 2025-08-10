from tipoFuego import TipoFuego


class Charmander(TipoFuego):

    def __init__(self, nombre, nivel, salud,llamarada_max, color): #acectamos los argumentos y con super() se lo pasamos a la padre
        super().__init__(nombre, nivel, salud,llamarada_max, color) #con posicional argument 


if __name__ == "__main__":
    charmander_1 = Charmander("fuego",500, 99,10,"rojo")
    print(charmander_1.salud) 






