A1 = (72, 75, 78, 80)
A2 = (74, 76, 79, 82)
if A1==A2 : 
    print("1/ les tuples s'egalent ")
else :
    print("1/ les tuples sont differents ")
A3=A1+A2
print("2/ la troisieme tuple est : ",A3)
print("3/ les mesures de l'appareil 1 sont : ",A1)
print("3/ les mesures de l'appareil 2 sont : ",A2)
s=0
for i in range(len(A1)):
    s=s+A1[i]
M1=s/len(A1)
print(f"4/ la moyenne des mesures de l'appareil A1 est: {M1:.2f}")
s=0
for i in range(len(A2)):
    s=s+A2[i]
M2=s/len(A2)
print(f"4/ la moyenne des mesures de l'appareil A2 est: {M2:.2f}")
if M1==M2:
    print("5/ les moyennes sont egaux")
else:
    if M1<M2:
       print("5/ la moyenne de l'appareil 2 est plus elevee" \
       " a celle de l'appareil 1")
    else:
         print("5/ la moyenne de l'appareil 1 est plus elevee" \
         " a celle de l'appareil 2")