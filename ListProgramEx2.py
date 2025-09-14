#   program to swap any two elements of a list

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
        a,b=(input("Enter first element you want to change  : "),
             input("Enter second element you want to change : "))
        if a in lst and b in lst:
            i = lst.index(a)
            j = lst.index(b)
            lst[i],lst[j] =lst[j],lst[i]
            print(f"The result is {lst}")
        else:
            print("Enter valid input")


