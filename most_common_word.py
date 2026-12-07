def most_common_word(sentence):
    if sentence == "":
        raise ValueError("Nothing was typed")
    words = sentence.split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1

    best_word = ""
    best_count = 0
    for word in counts:
        if counts[word] > best_count:
            best_count = counts[word]
            best_word = word
    return best_word


print(most_common_word(" הי שלום מה שלום הי "))
   







