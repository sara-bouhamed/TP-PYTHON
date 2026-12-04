ch=input("taper une chaine:")
cc=input("taper un caractere: ")
i=0
for c in ch :
    if c==cc:
        i=i+1
print("le nombre d occurences de",cc, "est", i)