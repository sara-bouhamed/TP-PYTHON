GA = {"Python", "C", "SQL","Git"} 
GB = {"Python", "Java", "SQL", "Linux"} 
print("1- les compétences communes sont : ",GA.intersection(GB))
print("2- les compétences propres au groupe A sont : ",GA-GB)
print("3- les compétences propres au groupe B sont : ",GB-GA)
print("4- les compétences disponibles sont : ",GA.union(GB))
if GA==GB:
    print("5- le groupe A possède toutes les compétences du groupe B ")
else :
    print("5- le groupe A ne possède pas toutes les compétences du groupe B ")

