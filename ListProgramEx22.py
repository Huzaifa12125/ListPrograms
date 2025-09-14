#   program to remove multiple elements from a list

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
        print("-"*50)
        temp = []
        n = int(input("Enter the number of elements you wanna remove : "))
        v = 1
        while v <= n:
            temp.append(lst.pop())
            v = v + 1
        else:
            print("-"*50)
            print("Removed items from the list" ,temp)
