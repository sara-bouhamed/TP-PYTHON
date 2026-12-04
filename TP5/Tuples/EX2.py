R = ("ECG001", "Patient A", 78, "Normal")
a=R[0]
b=R[1]
c=R[2]
d=R[3]
print(f"1/ les variables sont: a={R[0]} et b={R[1]} et c={R[2]} et d={R[3]}")
print("2/ ",a)
print(b)
print(c)
print(d)
a,b=b,a
print("3/ apres affectation, on a: a=",a,"et b=",b)
T=R[:1] + R[2:]
print("4/ lenouveau tuple contenant l'identifiant, la fréquence et le résultat est:",T)
K = (input("saisir la date de mesure:"),)
U=T+K
print(U)