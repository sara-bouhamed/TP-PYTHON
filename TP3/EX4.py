n=int(input("taper la valeur d'un nombre entier :"))
c=0
for i in range (1,n):
    if n%i==0:
     c=c+i
if c==n:
   print("le nbr est parfait")
else:
   print("le nbr n'est pas parfait")