t = int(input())
for i in range(t):
    n = int(input())
    s = list(map(int,input().split()))

    s.sort()

    min_diff = s[1]-s[0]
    for i in range(2,n):
        if min_diff>s[i]-s[i-1]:
            min_diff = s[i]-s[i-1]

    print(min_diff)


