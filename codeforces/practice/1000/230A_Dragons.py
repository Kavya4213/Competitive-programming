s,n = map(int,input().split())
a = []
for i in range(n):
    a.append(list(map(int,input().split())))

a.sort(key = lambda x:(x[0],-x[1])) #Here I have sorted the nested loop by first non decreasing order of x[0] and then non increasing order of x[1](represented using the minus sign, it reverses the sorting order for that element)
can_defeat = True
for i in a:
    if s <=i[0]:
        can_defeat = False
        break
    s+=i[1]

print("YES") if can_defeat else print("NO")

