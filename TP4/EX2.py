N=int(input("taper la valeur de N :"))
for i in range(1,N+1) :
    for j in range(1,N+1) :
        p=i*j
        print(f"{p:4d}",end="")
    print()