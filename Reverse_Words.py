# Reverse a sentence word by word Using For Loop (Without Slicing)
def reverse_sentence(str):
    words = str.split()
    reverse = []

    for word in words:
        reverse.insert(0, word)

    return " ".join(reverse)

sentence = input("Enter a sentence: ")
print(reverse_sentence(sentence))