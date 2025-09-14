#   program to print positive numbers in a list

n = int(input("Enter how many elements you want to add: "))
if n<=0:
    print("Enter positive values")
lst = []
for i in range(1,n+1):
    ele = input("Enter element : ")
    lst.append(ele)
else:
    res = []
    print(lst)
    for i in lst:
        if i.isdigit() and int(i)>0:
            res.append(int(i))
        else:
            print(f"{i} is not valid")
    else:
        print("Positive numbers are ",res)