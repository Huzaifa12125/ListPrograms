#   program to print odd number in a list

print("-" * 40)
n = int(input("Enter how many elements you want to add: "))
print("-" * 40)
if n <= 0:
    print("-" * 40)
    print("Enter positive values ")
else:
    lst = []
    for i in range(1, n + 1):
        val = (input("Enter the values of list : "))
        lst.append(val)
    else:
        print("-" * 40)
        print(lst)
        print("-" * 40)
        odd = []
        for i in lst:
            if i.isdigit():
                if int(i) % 2 == 0:
                    odd.append(i)
            else:
                print(f"{i} is Invalid Input")
                break
        else:
            print("Odd numbers in a list are ", odd, end="")
            print()
            print("-" * 40)
