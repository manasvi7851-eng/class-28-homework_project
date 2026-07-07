class reverse:
    def __init__(self, word=""): 
        self.user_word = word 
    def rev(self):
        return self.user_word[::-1] 
input_word = input("Type a word: ")
reversing = reverse(input_word)
reversed_word = reversing.rev()
print(f"Your word backward is: {reversed_word}")