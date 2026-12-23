P="Écrire un programme qui demande à l'utilisateur " \
"de saisir une phrase relative au domaine biomédical"
P=P.upper()
print("1/ la phrase en majuscule est:",P)
P=P.lower()
print("2/ la phrase en miniscule est:",P)
print("3/ le nombre de caractères est : ",len(P))
M=1
for m in P :
    if m==" " :
        M=M+1
print("4/ le nombre de mots est : ",M)
N=0
for i in P :
    if i in "AEUOYIaeuoiy":
     N=N+1
print("5/ le nombre de voyelles est : ",N)
print("6/ la phrase est : ",P.splitlines())
M=[]
m=""
for c in P + " ":
   if c!=" ":
      m=m+c
   else :
      if m!="":
         M.append(m)
         m=""
ML=""
for m in M :
   if len(m)>len(ML):
      ML=m
print("7/ le mot le plus long est :",ML)
