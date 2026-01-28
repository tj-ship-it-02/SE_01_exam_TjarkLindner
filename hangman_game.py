import random

print(f"\nWelcome to Hangtree, my friend. Your job is to guess my word or phrase.")
print(f"If guess a letter correct behind '_' will reveal. If not the wrong counter goes up. If it reaches you lost.")
print(f"If you've guessed all the letters you won. LET'S GOO!!\n")


words_list = ["apple tree", "bananas", "coding", "mouse click", "curiosity-driven", "love", "fast-shipping", "example", "eating", "training"]

correctly_guessed_letters = []

guessed_random_word = random.choice(words_list)

# print(guessed_random_word)

for symbol in guessed_random_word:
    if " " in symbol:
        print(f" ", end="")
    elif "-" in symbol:
        print(f" ", end="")
    else:
        print(f"_ ", end="")


def get_validated_user_input():

    while True:
        user_guess = input("\n\nGuess the word. Guess with a single letter input. ").lower()

        if user_guess.isnumeric():
            print("No numbers allowed. Only a single letter.")
            continue
        elif len(user_guess) != 1:
            print("Your input needs to be a single letter only!")
            continue
        elif not user_guess in guessed_random_word:
            print("Your guess in not in my word hehe. Try again. One wrong counter up! Remember, you only got 5. ")
            user_guess = "wrong"
            return user_guess
        else:
            return user_guess
        

def update_dashed_word():
    for char in guessed_random_word:
        if char == " " or char == "-":
            print(" ", end=" ")
        elif char in correctly_guessed_letters: 
            print(char, end=" ")
        else:
            print("_", end=" ")

def check_if_won():
    for char in guessed_random_word:
        if char != " " and char != "-":
            if char not in correctly_guessed_letters:
                return False
    return True



wrong_guesses_counter = 0


while True:

    user_guess = get_validated_user_input()
    

    if user_guess == "wrong":
        wrong_guesses_counter = wrong_guesses_counter + 1
        print(f"\nWrong counter score: {wrong_guesses_counter}!")
        update_dashed_word()
        if wrong_guesses_counter == 5:
            print(f"\nOhh maaan, you've lost the game! The correct word you should have guessed was '{guessed_random_word}'")
            exit()
        continue
    else:
        correctly_guessed_letters.append(user_guess)
        update_dashed_word()
        print(f"\nWrong counter score: {wrong_guesses_counter}!")
    
    if check_if_won():
        print(f"\nYou've won! The word was '{guessed_random_word}'")
        print(f"\nWrong counter score: {wrong_guesses_counter}!")
        break
    















