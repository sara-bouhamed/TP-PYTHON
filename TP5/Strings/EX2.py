R = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print("1/ le rapport est : ",R)
print("2/ le nombre de caractères est : ",len(R))
print("3/ le nombre de fois où le mot ECG apparaît est : "
,R.count("ECG"))
if "Normal" in R :
  print("4/ la chaîne  contient  Normal")
else :
  print("la chaîne ne contient pas Normal")
C=R.replace("Normal" ,  "À vérifier" )
print("5/",C)
print("6/ le rapport est : ",C.splitlines())