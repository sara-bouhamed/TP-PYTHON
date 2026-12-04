ch=input("taper la chaine de caractére: ")
r=""
for c in ch:
    if c not in r:
        r=r+c
print("caractéres uniques: ",r)