file = open("sample.txt", "r")
content = file.read()
words = content.split()
word_count = {}
for word in words:
    word = word.lower()
    word = word.strip(".,!?;:")
    word_count[word]=word_count.get(word,0)+1
print(word_count)
file.close()