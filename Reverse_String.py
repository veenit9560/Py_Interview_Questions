# Reverse a String in Python Using a For Loop
def reverse_string(str):
    reversed_str = ""
    for char in str:
        reversed_str = char + reversed_str
    return reversed_str

String = input("Enter a string: ")
reversed_string = reverse_string(String)
print("Reversed string:", reversed_string)