#"encapsulamiento: permite ocultar detalles de inplementacion
# de un objeto unicamente exponiendo lo que es realmente
# necesario para que otros objetos interactuen con el creado"

class pikachu:
    tipo = "electrico" 
    def __init__(self,nombre, nivel, salud,amperaje_max,voltaje_max,color):
        self.nombre = nombre
        self.nivel = nivel
        self.salud = salud
        self.amperaje_max = amperaje_max
        self.voltaje_max = voltaje_max
        self.color = color
    def atacar(self):
        print(f"ataca y genera un daño de {self.nivel/4}")

pikachu_1 = pikachu("pika", 99, 100)

pikachu_2 = pikachu("rasca", 999, 1000)


print(f"el pikachu llamado {pikachu_1.nombre} ha atacado.")
pikachu_1.atacar()

print(f"el pikachu llamado {pikachu_2.nombre} ha atacado.")
pikachu_2.atacar()

