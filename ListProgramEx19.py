#   program to print negative number in a list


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
        if i.isalpha():
            print(f"{i} is Invalid input")
        else:
            if int(i)<0:
                res.append(i)
            else:
                print(f"{i} is not negative number")
    else:
        print("-"*40)
        print("Negative numbers are ",res)