N=int(input("taper la valeur de N: "))
for i in range(2,N+1):
    premier=True
    for d in range(2,i):
        if i%d==0:
          premier=False
          break
    if premier:
        print(i)