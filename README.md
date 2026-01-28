# SE_01_exam_TjarkLindner

In hangman_game.py file you will find a simplified game for hangman.

What functions / features it includes:

- having a list with 10 random words
- in each game, one word will automatically be selected from the list (words_list[])
- in order to hide the word and exchange each letter with an '\_' for loops are being used
  - if words contain '-" or ' ' (space), they will be translated into spaces instead of another '\_'
- the user can start guessing the the letters, but their input will be validated that it's a 1 letter input and not a number.
  - also case sensitivity is included in the function
- if the user input is valid but 'incorrect' meaning the guess is not in the word, it will be returned as 'wrong' for later wrong counters purpose and evaluating win conditions
- if the user input is 'correct', the right-guessed-letter will be added to another list (correctly\*guessed_letters[]) in order to evaluate for win conditions later -> evaluate win cond to true, if correctly_guessed_letters contains all the letters of the guessed_random_word
- in the finale while loop which runs the game, the program evulates for wrong guesses and also stops the program if the user did 5 wrong guesses, meaning they lost the game. They'll get losing print with the word they should have guessed
  - each round the dashed word will be printed with the updated correct cases (if there are any)
  - if the guess is right and finally fills the second list with all the letters of the right word / sees the full word and no '\_' anymore, the user gets the winning print
