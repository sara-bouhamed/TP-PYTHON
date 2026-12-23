q= int(input("saisir la quantite achetee"))
p= int(input("saisir le prix unitaire"))
print("la quantite achete est : " ,q)
print("le prix unitaire est :" ,p)
a= p * q
print("le prix total est :" ,a )
h= (a*15)//100
print("le montant de la reduction est :" ,h)
v= a-h
print("la valeur de prix final est :" ,v)