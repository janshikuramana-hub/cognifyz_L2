file = open("sample.txt", "r")

text = file.read()

words = text.split()

word_count = {}

for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print("Word Count:")

for word in sorted(word_count):
    print(word, ":", word_count[word])

file.close()