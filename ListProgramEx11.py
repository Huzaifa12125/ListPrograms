#   program to find the second largest in a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst.append(val)
    else:
        print(lst)
        res = ""
        for i in lst:
            if not i.isdigit():
                print(f"{i} is Invalid Input")
                break
            else:
                res = sorted(set(lst))
        else:
            print("The second largest value in list is ",res[-2])

