n=input("Enter the story")
words=n.split()
articles=['a','an','the']
result=[word
       for word in words 
          if word.lower() not in articles]
print(' '.join(result))
