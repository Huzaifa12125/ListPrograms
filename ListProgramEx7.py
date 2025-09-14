#   program to find the sum of a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst.append(val)
    else:
        print("List is ",lst)
        sum = 0
        for i in lst:
            if i.isdigit():
                sum += int(i)
            elif not i.isdigit():
                print(f"{i} is invalid input")
            break

        else:
            print("-"*40)
            print(f"The sum of elements of list is {sum}")
            print("-" * 40)