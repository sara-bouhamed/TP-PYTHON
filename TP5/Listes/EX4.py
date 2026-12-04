A = [36.8, 37.2, 37.0, 36.9]
B = [37.1, 38.0, 37.5, 37.3]
P=A+B
print("1/ la nouvelle liste est : ",P)
s=0
for i in range(len(P)):
    s=s+P[i]
M=s/len(P)
print(f"2/ la moyenne des mesures des deux patients est: {M:.2f}")
print("3/ la valeur maximale est:",max(P))
print("4/ la valeur minimal est:",min(P))
for i in range(len(P)):
    if P[i]>37.5:
        print("5/ les mesures supérieures à 37.5 sont:",P[i])
print("6/ la nouvelle liste contenant les mesures des deux patients triés par ordre croissant est:",sorted(P))