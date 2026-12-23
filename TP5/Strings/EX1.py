I = "  p001-2026  " 
print("1/ la chaîne initiale est:",I)
E=""
for e in I :
  if e != " ":
    E=E+e
I=E
print("2/ la chaîne apres la suppression des espaces au debut" \
" et a la fin est:",I)
I=I.upper()
print("3/ la chaîne en majuscule est:",I)
C=""
for e in I:
   if e=="-":
      C=C+"_"
   else :
      C=C+e
I=C
print("4/",I)
if I.startswith("P001"):
 print("5/ il commence par P001")
else:
 print("false")
if "2026" in I :
  print("6/ la chaîne  contient  2026")
else :
  print("la chaîne ne contient pas 2026")
print("7/",I)
      

