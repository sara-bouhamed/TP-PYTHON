P= {"id": "P001","nom": "Ahmed","age": 25,"taille": 1.75,"poids": 70.5,    "groupe_sanguin": 
"O+"}
print("le dictionnaire complet est : ",P)
print(P["nom"])
print(P["age"])
print(P["groupe_sanguin"])
P.update(({"poids":72.0}))
print("le dictionnaire complet est : ",P)
P["sexe"]="M"
print("le dictionnaire complet est : ",P)
P.pop("taille")
print("le dictionnaire complet est : ",P)
print("les clés sont : ",P.keys())
print("les valeurs sont : ",P.values())
for i in P:
     print('"' ,i, '"' , ':' ,P[i],end= "\n")




