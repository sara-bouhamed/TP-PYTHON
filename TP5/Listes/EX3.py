E = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
print("1/ tous les équipements sont:",E)
E.append("Défibrillateur")
print("2/ la nouvelle liste d équipement est:",E)
for i in range(len(E)):
    if E[i]=="Scanner":
        E.pop(i)
        break
print("3/ la nouvelle liste d'équipement apres suprimmation est:",E)
if "ECG" in E:
    print("4/ 'ECG' existe dans la liste")
else:
     print("4/ 'ECG' n'existe pas dans la liste")
j=""
s=0
print("5/ les équipements dont le nom contient plus de 8 caractères sont:")
for i in range(len(E)):
    for c in E[i]:
        j=j+c
        s=s+1
    while s>8:
        print(E[i])
        break
T=0
for i in range(len(E)):
    T=T+1
print("6/ le nombre total d'équipements est:",T)
V=E.copy()
print("7/ la nouvelle liste est: V=",V)
print("les deux listes sont: E=",E,"et V=",V)