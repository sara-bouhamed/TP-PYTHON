n = int(input("taper un nombre : "))
ch = str(n)
p = len(ch)
s = 0
for c in ch:
    s = s + int(c) ** p
if s == n:
    print("1/",n, "est Armstrong")
else:
    print("1/",n, "n'est pas Armstrong")


N = int(input("taper N : "))

for n in range(1, N+1):
    s = str(n)
    p = len(s)
    somme = 0
    for c in s:
        somme = somme + int(c) ** p
    if somme == n:
        print("2/",n, "est Armstrong")
    else :
        print("2/",n, "n'est pas Armstrong")
