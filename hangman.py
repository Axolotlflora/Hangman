import random

# Generate a random word (5 - 10)
# Make clue by revealing letters

# apple
# p
# _____
# _pp_e

# Function that shows all the letters not in the word
# check whether if the word is a letter or the full word

# Make stickman

def generate_word():
    result = ""
    for x in range(random.randrange(5, 10)):
        result += random.choice("qwertyuiopasdfghjklzxcvbnm")
    return result

def make_clue(secret, guessed_letter, correct_letters_guessed):
    clue = ""
    for x in secret:
        if x in correct_letters_guessed:
            clue += x
        else:
            clue += "_"
    return clue

def make_stickman(wrong_guesses):
    wrong_guesses = len(wrong_guesses)
    if wrong_guesses == 1:
        print(" O ")
    elif wrong_guesses == 2:
        print(" O ")
        print(" | ")
    elif wrong_guesses == 3:
        print(" O ")
        print("/| ")
    elif wrong_guesses == 4:
        print(" O ")
        print(r"/|\ ")
    elif wrong_guesses == 5:
        print(" O ")
        print(r"/|\ ")
        print("/")
    elif wrong_guesses == 6:
        print(" O ")
        print(r"/|\ ")
        print(r"/ \ ")

def incorrect(input):
    result = ""
    for i in range(len(input)):
        if i == 0:
            result += input[i]
        else:
            result += ", " + input[i]
    
    print(f"The incorrect letters are: {result}")


# a, b, b


secret = generate_word()
correct_letters_guessed = ""
incorrect_letters_guessed = ""
# print(secret)

while True:
    guess = input("Enter a letter to guess the word: ").lower()

    if len(guess) == 1:
        if guess in secret:
            if guess in correct_letters_guessed:
                print("Already used!")
            else:
                correct_letters_guessed += guess
        else:
            if guess in incorrect_letters_guessed:
                print("Already used!")
            else:
                incorrect_letters_guessed += guess

    make_stickman(incorrect_letters_guessed)
    incorrect(incorrect_letters_guessed)
    print(make_clue(secret, guess, correct_letters_guessed))

    if make_clue(secret, guess, correct_letters_guessed).count("_") == 0:
        print("You win")
        break
    elif len(incorrect_letters_guessed) == 5:
        print("You lose")
        print(secret)
        break