n = int(input())
a = list(map(int,input().split()))
a.sort()
sum = 0
for i in a:
    sum+=i

a.reverse()

count=0
newsum = 0
for i in a:
    if newsum>sum-newsum:
        break
    count+=1
    newsum+=i
print(count)