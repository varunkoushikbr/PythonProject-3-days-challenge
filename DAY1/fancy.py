num=input("Enter the 4 digit no:")
if len(num)!=4 or not num.isdigit():
    print("Get Away")
else:
    increasing=True
    decreasing=True

    for i in range(3):
        if num[i]>=num[i+1]:
            increasing=False
        if num[i]<=num[i+1]:
            decreasing=False
    if increasing:
        print("Fancy Number")
    elif decreasing:
        print("fancy numbers")
    else:
        print("Not a fancy number")
    
    