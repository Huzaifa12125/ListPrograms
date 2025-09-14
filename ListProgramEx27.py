#   program to print duplicates from a list of integers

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
        duplicate = []
        for i in lst:
            if lst.count(i) > 1 and i not in duplicate:
                duplicate.append(i)
        print(duplicate)


