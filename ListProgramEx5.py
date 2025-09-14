#   program to find the different ways to clear a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst.append(val)
    else:
        print("List before clear",lst)
        print("Length before clear the list", len(lst))
        lst.clear()
        print("List after clear",lst)
        print("Length after clear the list",len(lst))

#   another example

print("-"*40)
print("\t\tAnother Example")
print("-"*40)
n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst1 = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst1.append(val)
    else:
        print("List before clear",lst1)
        print("Length before clear the list",len(lst1))
        del lst1[:]
        print("List after clear",lst1)
        print("Length after clear the list",len(lst1))