n,m = map(int,input().split())

a = list(map(int,input().split()))
a.sort()
min_diff = a[n-1]-a[0]
for i in range(1,m-n+1):
    diff = a[i+n-1]-a[i]
    if diff<min_diff:
        min_diff = diff

print(min_diff)