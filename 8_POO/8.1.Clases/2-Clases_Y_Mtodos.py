
class pikachu:
    tipo = "electrico" 
    def __init__(self,nombre, nivel, salud):
        self.nombre = nombre
        self.nivel = nivel
        self.salud = salud
    def atacar(self):
        print(f"ataca y genera un daño de {self.nivel/4}")

pikachu_1 = pikachu("pika", 99, 100)
pikachu_2 = pikachu("rasca", 999, 1000)


print(f"el pikachu llamado {pikachu_1.nombre} ha atacado.")
pikachu_1.atacar()

print(f"el pikachu llamado {pikachu_2.nombre} ha atacado.")
pikachu_2.atacar()