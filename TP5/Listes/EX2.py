F=[72, 75, 80, 78, 85, 90, 76, 82]
print("1/ les frequences sont:",F)
f=int(input("Ajouter une nouvelle mesure:"))
F.append(f)
print("2/ la nouvelle liste de frequences est:",F)
print("3/ les fréquences par ordre croissant:",sorted(F))
print("4/ les fréquences par ordre decroissant:",sorted(F,reverse=True))
print("5/ le nombre de mesures égales à 80 est:",F.count(80))
if 90 in F:
    print("6/ la fréquence 90 existe dans la liste")
else:
    print("6/ la fréquence 90 n existe pas dans la liste")
T=[]
for i in range(len(F)):
    if F[i]>80:
        T.append(F[i])
print("7/ la liste contenant uniquement les fréquences supérieures à 80 est:",T)
s=0
for i in range(len(F)):
    s=s+F[i]
M=s/len(F)
print(f"8/ la moyenne des fréquences est: {M:.2f}")