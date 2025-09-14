#   program to find the n smallest elements from a list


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
        for i in lst:
            if not i.isdigit():
                print("Invalid Inputs")
                break
        else:
            n = int(input("Enter the number of elements you want : "))
            if n < 0:
                print("Enter valid positive values ")
            else:
                small = []
                lst1 = sorted(set(lst),reverse=True)
                for val in lst1[-1:-n-1:-1]:
                    small.append(val)
                else:
                    print("-"*40)
                    print(f"The {n} smallest elements of list are : \n{small}")

