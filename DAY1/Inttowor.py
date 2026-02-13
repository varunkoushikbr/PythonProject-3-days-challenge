n=input("Enter the number")

digit={
    '0':'Zero',
    '1':'one',
    '2':'Two',
    '3':'Three',
    '4':'Four',
    '5':'Five',
    '6':'Six',
    '7':'Seven',
    '8':'Eight',
    '9':'Nine'

}
for i in n:
    print(digit[i],end=' ')