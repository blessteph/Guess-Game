secret_word = "mango"
guess = ""
guess_count = 0 #keeps track of how many times a user has guessed a word
guess_limit = 5 #sets a limit of 5 guesses
out_of_guesses = False # tells if the user is out of guesses

print("Welcome to the Guess Game")
prompt = input ("Enter your guess: ")

while guess != secret_word and not out_of_guesses:
    if guess_count < guess_limit:  #checks if the user has more guesses
        guess = input("Try another guess: ")
        guess_count += 1 #adds 1 to the guess count
    else:
        out_of_guesses = True
if out_of_guesses:
    print("Out of guesses. You lose!")
else:
    print("You guessed correctly. You win!")

