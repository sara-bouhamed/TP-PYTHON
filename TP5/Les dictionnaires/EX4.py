P= {"P001": {"nom": "Ahmed", "age": 25,"temperature": 37.1},
    "P002": {"nom": "Sara","age": 30,"temperature": 36.8},
    "P003": {"nom": "Youssef","age": 40,"temperature": 37.5}} 
for i in P:
     print('1/ "' ,i, '"' , ':' ,P[i],end= "\n")
print(P["P002"]["nom"])
print(P["P003"]["temperature"])
N=input("taper le nom de patient ")
A=int(input("taper la valeur de son age "))
T=float(input("taper la valeur de sa temperature "))
P.update({"P004":{"nom": N, "age": A, "temperature": T,}})
print("4/ les constants sont: ",P)
a=int(input("taper la valeur de age "))
P["P001"]["age"]=a
print("5/ le dictionnaire des patients : ",P)

s=0
for b in P:
     s=s+P[b]["temperature"]
MN=s/len(P)
print("6/",MN)
for b,c in P.items():
     if c["temperature"]>37:
      print(b,":",c["nom"],"-",c["temperature"])
print("8/ le nombre total de patients est : ",len(P))
          
