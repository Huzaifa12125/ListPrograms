#   program to clone or copy a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst1 = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst1.append(val)
    else:
        print("List first before cloning ",lst1,id(lst1))
        lst2 = lst1
        print("List second after cloning ",lst2,id(lst2))