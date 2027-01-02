## Remove a given word from a list and strip it at the same time

def remove_word(l, word):
    new_list = []

    for item in l:
        if item != word:
            new_list.append(item.strip(word))

    return new_list


l = ["Dhruv", "Anand", "Patel", "Dhruv"]
word = "Dhruv"

print(remove_word(l, word))