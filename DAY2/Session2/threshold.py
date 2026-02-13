num_list =(input("Enter a list of tuples: ").split)
k=int(input("Enter the threashold\n"))

processed_num=[]

print("The number with freq > k")

for num in num_list:
    if num not in processed_num:
        count=0
        for i in num_list:
            if i==num:
                count+=1
            if count>k:
                count+=1
        if count>k:
            print(f"Number {num}:{count} times")
        processed_num.append(num)