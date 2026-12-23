SA = {"P001", "P002", "P003", "P004", "P005"} 
SB = {"P003", "P004", "P006", "P007"} 
print("1- les patients du service A sont : ",SA)
print("2- les patients du service B sont : ",SB)
print("3- les patients suivis par les deux services sont : "
,SA.intersection(SB))
print("4- les patients suivis uniquement par le service A sont : "
,SA-SB)
print("5- les patients suivis uniquement par le service B sont : "
,SB-SA)
