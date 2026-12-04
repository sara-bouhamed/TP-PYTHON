N=int(input("taper la valeur de N : "))
for j in range(1,N//2 +1):
    s=0
    for i in range(1,j) :
      if j%i == 0 :
        s=s+i
    if s==j :
       print(j ,"est parfait")