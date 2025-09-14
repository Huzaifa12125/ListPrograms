#   multiply all numbers in a list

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
        mul = 1
        for val in lst:
            if val.isdigit():
                mul *= val
            else:
                print(f"{val} is Invalid value")
                break
        else:
            print(f"The multiply of all elements of list is {mul}")