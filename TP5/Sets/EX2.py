
D = ["EQ001","EQ002", "EQ003","EQ002","EQ004","EQ001","EQ005",
 "EQ003"]
print("1- la liste en ensemble est : ",set(D))
print("2- les identifiants uniques sont : ",set(D))
print("3- le nombre des identifiants uniques sont : ",len(D))
if len(D)==len(set(D)) :
    print("4- le nombre de l'ensemble et de la liste sont egaux")
else :
  if len(D)<len(set(D)) :
    print("4- le nombre de l'ensemble est plus elevee que celle de la liste")
  else :
     print("4- le nombre de la liste est plus elevee que celle de l'ensemble ")
     for i in set(D) :
        if D.count(i)>1:
         print("5- les identifiants apparaissant plusieurs fois sont : ", i)
          

