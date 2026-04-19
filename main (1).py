import random
GoodWords = ['rainbow', 'computer', 'bag', 'game', 'board', 'water', 'player', 'python', 'science', 'programming', 'reverse', 'water']
word = random.choice(GoodWords)
print('Welcome to Hangman!')
guesses = ''
stages = ["", "_______    ", "|      |     ", "|       0      ", "|       /|\     ", "|        / \  ", "|"]
turns = 6
while turns > 0:
    failed = 0
if char in guesses:
    print(char)
else:
    print("_")
    failed += 1
if failed == 0:
    print("You Win!")
    print("The word is: ", word)
guess = input("guess a character/letter:")
guesses += guess
if guess not in GoodWords:
    turns -= 1
    print("It is Wrong!")
