# # Ask the user to enter a sentence, then print:

# Total number of characters
# Total number of words
# The sentence in uppercase
# The sentence in lowercase
# The reversed sentence
# Whether it starts with "Hello"
# Whether it ends with "."
# How many times the letter "a" appears

sentence = input("Enter your sentence words only: ")
spliter = sentence.split()
up = sentence.upper()
low = sentence.lower()
al = sentence.lower()
start = al.startswith("hello")
end = sentence.endswith(".")

print("characters =", len(sentence), "characters")
print("words =", len(spliter), "words")
print("in uppercase =", up)
print("lowercase =", low)
print("reversed =", sentence[::-1])
print("starts with Hello =", start)
print('ends with "." =', end)
print('a appears =', low.count("a"), "times")