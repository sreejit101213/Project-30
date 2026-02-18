class Reverse:
    def __init__(self, s=""):
        self.s = s   # default value is empty string

    def get_reverse(self):
        return self.s[::-1]   # return reversed string


# Take input from the user
word = input("Enter a word: ")

# Create object with user input
obj = Reverse(word)

# Print reversed string
print("Reversed string:", obj.get_reverse())
