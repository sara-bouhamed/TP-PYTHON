P = ("P001", "Ahmed", 25, 1.75, 70.5)
print("1/ le tuple est:",P)
print("2/ l'identifiant du patient est:",P[0])
print("3/ le nom du patient est:",P[1])
print("4/ son âge est:",P[2])
print(f"5/ sa taille est: {P[3]}, et son poids est: {P[4]}")
print("6/ le nombre d'éléments du tuple est:",len(P))
if "Ahmed" in P:
    print("7/ le nom 'Ahmed' existe dans le tuple")
else:
     print("7/ le nom 'Ahmed' n'existe pas dans le tuple")
A=int(input("8/  modifier l'âge du patient:"))
print("le tuple apres modification est:",P,"\n","on peut constater que les elements du tuple ne changent jamais")
