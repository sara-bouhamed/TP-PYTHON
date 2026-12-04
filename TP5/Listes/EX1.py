T=[36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print("1/ la liste des temperatures est :",T)
print("2/ la première température est ",T[0])
print("la dernière température est ",T[len(T)-1])
print("3/ la température enregistrée à la troisième heure est: ",T[2])
T.append(37.2)
print("4/ la liste des temperatures est :",T)
T[1]=37.0
print("5/ la liste modifiee est: ",T)
for i in range (len(T)):
    if T[i] == 38.2:
        T.pop(i)
        break
print("6/ la liste apres la suprimmation est: ",T)
print("7/ le nombre de températures enregistrées est:",len(T))
s=0
for i in range(len(T)):
    s=s+T[i]
M=s/len(T)
print(f"8/ la température moyenne est: {M:.2f}")
print("9/ la température maximale est:",max(T))
print("la température minimale est:",min(T))
for i in range(len(T)):
    if T[i]>37.5:
        print("10/ les températures supérieures à 37.5 °C sont:",T[i])