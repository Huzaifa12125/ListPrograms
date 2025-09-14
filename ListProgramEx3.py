#  program ways to find the length of list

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
        print(len(lst))


print("-"*40)
print("Another example")
#   another example
count = 0
for i in lst:
    count += 1
print(count)


