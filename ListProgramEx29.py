#   sum of number of digit in a list

n = int(input("Enter how many elements you want to add: "))
if n <= 0:
    print("Enter positive values ")
else:
    lst = []
    for i in range(1,n+1):
        val = int(input("Enter the values of list : "))
        lst.append(val)
    else:
        print(lst)
        n = int(input("Enter which number sum you want : "))
        sum = 0
        if n in lst:
            i = n
            while i>0:
                r = i%10
                sum = sum + r
                i = i//10
        print(sum)
