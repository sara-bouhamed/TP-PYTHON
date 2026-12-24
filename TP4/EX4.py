CP = input("taper la chaine principale :")
SC = input("taper la sous chaine :")
for i in range(len(CP)):
    j=0
    while j < len(SC) and i+j < len(CP) and CP[i+j] == SC[j]:
        j = j + 1
    if j == len(SC):
        print("la sous chaine est presente dans la chaine principale a la position", i)
        break
else :
    print("la sous chaine n'est pas presente dans la chaine principale")