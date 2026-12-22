n = int(input())

a = list(map(int,input().split()))
is_Easy = True
for i in a:
    if i==1:
        is_Easy = False
        print("HARD")
        break

if is_Easy:
    print("EASY")