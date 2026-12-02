word = input("insert the word:")
reversal = "" 
for i in range(len(word)-1,-1,-1):
    reversal += word[i]
print(reversal)


