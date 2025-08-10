class pikachu:

    __tipo = "electrico" 

    def __init__(self,nombre, nivel, salud,amperaje_max,voltaje_max,color):
        self.nombre = nombre
        self.__nivel = nivel
        self.__salud = salud
        self.amperaje_max = amperaje_max #con Un guion(_) quiere decir que estos metodos no debe ser absedidos pero el programa no me lo proive
        self.voltaje_max = voltaje_max #name maning con dos guiones (_._)
        self.color = color

    def atacar(self):
        print(f"ataca y genera un daño de {self.nivel/4}")

pikachu_1 = pikachu("pika", 99, 100,8,9,"amarillo")
print(f"el pikachu llamado {pikachu_1.nombre} ha atacado.")
pikachu_1.atacar()

pikachu_2 = pikachu("rasca", 999, 1000,9,2,"amarillo")
print(f"el pikachu llamado {pikachu_2.nombre} ha atacado.")
pikachu_2.atacar()