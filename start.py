import random

print(f"\n Welcome to Hangtree, my friend. Your job is to guess my word or phrase.")
print(f"If guess a letter correct behind '_' will reveal. If not the wrong counter goes up. If it reaches you lost.")
print(f"If you've guessed all the letters you won. LET'S GOO!! \n")


words_list = ["apple tree", "bananas", "coding", "mouse click", "curiosity-driven", "love", "fast-shipping", "example", "eating", "training"]

guessed_random_word = random.choice(words_list)

print(guessed_random_word)

def print_dashed_word():
    for symbol in guessed_random_word:
        if " " in symbol:
            print(f" ", end="")
        elif "-" in symbol:
            print(f" ", end="")
        else:
            print(f"_ ", end="")


def get_validated_user_input():
    print_dashed_word()

    while True:
        user_guess = input("\n\nGuess the word. Guess with a single letter input. ").lower()

        if user_guess.isnumeric():
            print("No numbers allowed. Only a single letter.")
            continue
        elif len(user_guess) != 1:
            print("Your input needs to be a single letter only!")
            continue
        elif not user_guess in guessed_random_word:
            print("Your guess in not in my word hehe. Try again. ")
        else:
            return user_guess
        

def update_dashed_word():
    for correct_guess in guessed_random_word:
        if " " in correct_guess:
            print(f" ", end="")
        elif "-" in correct_guess:
            print(f" ", end="")
        elif user_guess in correct_guess:
            print(f"{user_guess}", end="")
        else:
            print(f"_ ", end="")

user_guess = get_validated_user_input()
update_dashed_word()





