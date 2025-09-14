#   program to check if any element exist in list or not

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
        ele = input("Enter the element you wanna check : ")
        if ele in lst:
            print(f"Element {ele} is present in the list")
        else:
            print(f"Element {ele} is not present in the list")


