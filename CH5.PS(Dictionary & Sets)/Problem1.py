# Create a Hindi-English Dictionary

hindi_words = {
    "Paani": "Water",
    "Kitab": "Book",
    "Ghar": "House",
    "Dost": "Friend",
    "Khana": "Food"
}

word = input("Enter Hindi word: ")

print("English Meaning:", hindi_words.get(word, "Word not found"))