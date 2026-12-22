n = input()
number_of_lucky = 0
for i in n:
    if int(i)==4 or int(i)==7:
        number_of_lucky +=1
is_lucky = True
for i in str(number_of_lucky):
    if i not in ["4","7"]:
        is_lucky = False
        break


print("YES") if is_lucky else print("NO")
        
