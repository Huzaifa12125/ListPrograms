#    program to remove empty list from a list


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
        lst1 = []
        for i in lst:
            if i == []:
               continue
            else:
                lst1.append(i)
        print(lst1)
