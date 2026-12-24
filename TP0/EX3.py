A = int(input("Donner le nombre de A : "))
T = int(input("Donner le nombre de T : "))
G = int(input("Donner le nombre de G : "))
C = int(input("Donner le nombre de C : "))

t = A + T + G + C

GC = ((G + C) / t) * 100

print("Le pourcentage de GC est :", GC, "%")