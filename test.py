def number_pattern(n):
    for i in range(1,n):
        return i
fake = (number_pattern(4))
print(fake)

for i in range(1,8):
    print(i,end="")
 words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(word):
    return len(word) > 4

long_words = list(filter(is_long_word, words))
print(long_words) # ['mountain', 'river', 'cloud']


