def count_characters(text):
    return(len(text))

def count_words(text):
    words = text.split()
    return len(words)

def count_lines(text):
    lines = 0
    for i in text.split("\n"):
        lines += 1
    return lines


def find_longest_word(text):
    words = text.split()

    longest = ""

    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

def search_word(text, word):
    words = text.split()

    count = 0
    for i in words:
        clean = i.strip().lower()

        if clean == word.lower():
            count += 1
    return count