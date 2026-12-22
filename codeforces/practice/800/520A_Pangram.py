n = int(input())
s = input()
s = s.lower()
a = list("abcdefghijklmnopqrstuvwxyz")
is_there = True
for i in a:
    if i not in s:
        is_there = False
        break
print("YES") if is_there else print("NO")