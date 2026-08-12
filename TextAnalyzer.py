import text_tools as tt
try:
    filename = "article.txt"
    file = open(filename, "r")
    text = file.read()
    file.close


    print("Text Analyzer")
    print("-------------")
    print("characters:", tt.count_characters(text))
    print("Words:", tt.count_words(text))
    print("Lines:", tt.count_lines(text))
    print("Longest word:", tt.find_longest_word(text))

    search = input("Enter a word to search for: ")

    if search == "":
        print("Error: you must enter a word. ")
    else:
        result = tt.search_word(text, search)
        print("The word", search, "appears", result, "times")


except FileNotFoundError:
    print("Could not find file")
