print("Hello, My little coder!")
print("Welcome to the world of programming!")

answer1 = input("Will you play with me? Type 'yes' or 'no' ")
if answer1 == "yes":
    print("Great! Let's have some fun coding together!")
elif answer1 == "no":
    print("That's okay. Maybe next time!")
else:
    print("I didn't understand that. Please type 'yes' or 'no'.")
print("Let's start with a simple game.")
print("Rock, Paper, Scissors!")
print("I choose paper.")
answer2 = input("Now let me ask you, what do you choose? (rock/paper/scissors): ")
if answer2 == "rock":
    print("Oh no! I win! Paper beats rock.")
elif answer2 == "paper":
    print("It's a tie! We both chose paper.")
elif answer2 == "scissors":
    print("Congratulations! You win! Scissors beats paper.")
else:    
    print("I didn't understand that. Please choose rock, paper, or scissors.")
print("Thanks for playing! See you next time!")