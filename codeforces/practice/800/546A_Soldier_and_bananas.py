k,n,w = map(int, input().split())

money = 0
for i in range(1,w+1):
    money+= i*k

if money>n:
    print(money-n)
else:
    print(0)