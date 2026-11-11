words = "kabxak"
words = words.lower()

new_word = words[::-1]

if words == new_word:
    print(True)
else:
    print(False)