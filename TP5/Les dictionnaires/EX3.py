C={"temperature": 37.2, "frequence_cardiaque": 78,    "frequence_respiratoire": 16,    
"saturation_oxygene": 98}
print("1/ les constantes sont: ",C.keys())
print(C["temperature"])
C.update(({"requence_cardiaque":82}))
print("3/ les constants sont: ",C)
n=int(input("taper une valeur :"))
C.update({"pression_arterielle": n})
print("4/ les constants sont: ",C)
for i in C:
     print('"' ,i, '"' , ':' ,C[i],end= "\n")
s=0
for b in C.values():
     s=s+b
MN=s/len(C)
print("6/",MN)
LT=list(C.keys())
print("7/ la liste est : ",LT)

