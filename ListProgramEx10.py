#   program to find the largest of the list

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
        large = lst[1]
        for val in lst:
            if val.isdigit() and val > large:
                large = val
            else:
                continue
        print("The largest value of list is ",large)