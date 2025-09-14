#   program to print all odd numbers in a range

a,b=int(input("Enter from where to start:")),int(input("Enter where to end:"))
if a<=0 and b<=0:
    print("Enter positive values")
elif a>b:
    print("Enter valid values")
else:
    i = a
    while i<=b:
        if i==0:
            i = i+1
        elif i % 2 != 0:
            print(i,end=" ")
            i+=2
        else:
            i+=1
    else:
        i+=1

