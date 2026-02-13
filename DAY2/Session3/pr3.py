products=eval(input("Enter the dictionary of products an their places "))

sort_by=input("Key/prices:").strip().upper()

# key,kEy,k!=K
if sort_by=='KEY':
    sorted_dict=dict(sorted(products.item()))
elif sort_by=='PRICE':
    sorted_dict=dict(sorted(products.item(),key=lambda item:item[1]))
else:
    sorted_dict=products
    print("Invalid sort Option:")
print("Sorted Dictionary:",sorted_dict)