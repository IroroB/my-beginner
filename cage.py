def longest_word(sentence):
    longest = ""
    words = sentence.split()
    for word in words:
        if len(word) > len(longest):
            longest = word 
    return longest
song = longest_word(sentence="the world is a beautiful place")
print(song)
