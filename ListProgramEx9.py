#   program to find the smallest of a list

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
        small = lst[1]
        for i in lst:
            if i.isdigit() and i < small:
                small = i
            else:
                continue
        print("The small value in list is ",small)