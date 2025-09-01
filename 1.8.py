n=int(input())
f1=f2=1
print(f1, f2, end=" " )
a, b = f1, f2
for i in range(n-2):
    a, b = b, a+b
    print(b, end=" ")