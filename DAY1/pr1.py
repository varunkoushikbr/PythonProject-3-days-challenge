input_data=input("Enter Dimensions(n,m)")
a,b=input_data.split()
n=int(a)
m=int(b)
if(n*m)%2==0:
    print("yes")
else:
    print("no")
