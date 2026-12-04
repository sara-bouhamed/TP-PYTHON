E = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001":"Fonctionnel","ECH001": "Hors service"}
print("1/ les équipements sont: ",E.keys())
print("2/ l'état de l'équipement 'IRM001' est:",E["IRM001"])
E.update({"DEF001":"Fonctionnel"})
print("3/ les équipements sont: ",E)
E.update({"ECH001":"En maintenance"})
print("4/ les équipements sont: ",E)
E.pop("SCN001")
print("5/ les équipements sont: ",E)
print("6/ les équipements fonctionnels sont: ",end=" ")
compteur=0
for cle in E.keys():
    if E[cle]=="Fonctionnel":
        print(cle,end=" - ")
        compteur += 1
print()
print("7/ le nombre total d'équipements est:",len(E.keys()))
print("8/ le nombre d'équipements fonctionnels est:",compteur)