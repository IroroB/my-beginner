
for i in range (ord('a'),ord('z'), +1):
    print(chr(i))
import string 

print(string.ascii_lowercase)
print(" ".join(string.ascii_letters))

word = input("enter word:")
reversal = ""
for i in range (len(word)-1, -1, -1):
   reversal += word[i] 
if word == reversal:
        print(word,"is a palindrome")
else:
     print(word,"is not a palindrome")

numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result)
