
sentence = input("Enter a sentence: ")


words = sentence.split()
word_count = len(words)
print("\nNumber of words in the sentence:", word_count)


print("List of words:", words)


reversed_sentence = ' '.join(words[::-1])
print("Reversed sentence:", reversed_sentence)


word_lengths = tuple((word, len(word)) for word in words)
print("Tuple of word lengths:", word_lengths)
