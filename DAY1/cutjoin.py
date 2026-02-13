s1=input("Enter the string:")

mid=len(s1)//2

firstHalf=s1[:mid]
SecondHalf=s1[mid:]

rev_firstHalf=firstHalf[::-1]
rev_secondHalf=SecondHalf[::-1]

result=rev_firstHalf+rev_secondHalf
print(result)