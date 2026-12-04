n=int(input("taper un nombre entier positif: "))
s=0
m=n
while m>0:
    chiffre=m%10
    f=1
    for i in range(1,chiffre+1):
        f=f+1
        s=s+f
        m=m//10
if s==n:
    print("c'est un nbr fort")
else:
    print("ce n'est pas un nbr fort")