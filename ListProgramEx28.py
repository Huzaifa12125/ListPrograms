#   program to find the cumulative sum of a list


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
        sum = 0
        for i in lst:
            sum = sum + int(i)
        print(sum)