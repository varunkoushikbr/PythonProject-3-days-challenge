List_of_ids=input("Enter List of ID:").split()
Intial_set=set(List_of_ids)

duplicate_set=set()
for product in List_of_ids:
    if List_of_ids.count(product)>1:
        duplicate_set.add(product)

Result_set=Intial_set-duplicate_set
print("the resultant set is:",Result_set)