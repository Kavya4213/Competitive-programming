s = list(map(int,input().split("+")))
b = sorted(s)
b = list(str(i) for i in b)
a = "+".join(b)
print(a)

