import random

menta = 20

caracol1 = 0
caracol2 = 0

while True:
    avance_caracol1 = random.randint(1,4)
    avance_caracol2 = random.randint(1,4)

    caracol1 += avance_caracol1
    caracol2 += avance_caracol2

    print(f"el caracol 1 avanzo {avance_caracol1}, para un total de {caracol1}")
    print(f"el caracol 2 avanzo {avance_caracol2}, para un total de {caracol2}")
    print("-------------------------------------------")

    if caracol1 >= 20 or caracol2 >= 20:
        break


if caracol1 > caracol2:
    print("el caracol 1 gano")
elif caracol2 > caracol1:
    print("el caracol 2 gano")
else:
    print("empate")