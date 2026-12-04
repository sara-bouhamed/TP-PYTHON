ch=input("taper la chaine de caractére: ")
RT=""
i=0
while i<len(ch):
    nb=0
    for c in range(i,len(ch)):
        if ch[c]==ch[i]:
            nb=nb+1
        else:
            break
    RT=RT+ch[i]+str(nb)
    i=i+nb
print("RT: ",RT)