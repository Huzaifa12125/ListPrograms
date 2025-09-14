#   program to print all negative numbers in a range


a,b=int(input("Enter from where to start:")),int(input("Enter where to end:"))
if a>=0 and b>=0:
    print("Enter negative values")
elif a<b:
    print("Enter valid values")
else:
    i = a
    while i>=b:
        if i>=0:
            i-=1
        else:
            print(i)
            i -= 1