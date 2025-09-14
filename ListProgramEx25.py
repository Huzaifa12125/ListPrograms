#   program to count occurrence of an element in a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = (input("Enter the values of list : "))
        lst.append(val)
    else:
        print("-"*40)
        print(lst)
        count = 0
        n = input("Enter which element you want to check the occurrence : ")
        for i in lst:
            if i == n:
                count += 1
        print("-"*40)
        print(f"The element {n} is {count} times")

