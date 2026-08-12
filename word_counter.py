try:
    file = open("sample.txt", "r")
    content = file.read()

    if not content:
        print("The file is empty.")
    else:
        words = content.split()

        word_count = {}

        for word in words:
            word = word.lower()
            word = word.strip(".,!?;:")
            if word:
                word_count[word] = word_count.get(word, 0) + 1

        sorted_words = sorted(
            word_count.items(),
            key=lambda item: item[1],
            reverse=True
        )

        top_n = 10

        print(sorted_words[:top_n])

    file.close()

except FileNotFoundError:
    print("File not found.")
