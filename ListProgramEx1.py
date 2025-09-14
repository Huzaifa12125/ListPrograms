#    program to interchange first and last element in a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = input("Enter the values of list : ")
        lst.append(val)
    else:
        print(f"The input list is {lst}")
        temp = ""
        temp = lst.pop(len(lst)-1)
        lst.insert(0,temp)
        temp = lst.pop(1)
        lst.append(temp)
        print(f"The output list is {lst}")
