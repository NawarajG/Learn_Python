# Python program to count words and characters (excluding spaces)

# Taking sentence input from user
sentence = input("Enter a sentence: ")

# Counting words
word_count = len(sentence.split())

# Counting characters excluding spaces
character_count = len(sentence.replace(" ", ""))

# Displaying results
print("Total number of words:", word_count)
print("Total number of characters (excluding spaces):", character_count)