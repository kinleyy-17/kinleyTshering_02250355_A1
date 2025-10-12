"""
Part B: Games
This program implements two text-based games:
1. Guess Number Game: Guess a random number between 1 and 100 with hints and attempt counting.
2. Rock Paper Scissors Game: Play against a randomized computer opponent, tracking scores over multiple rounds.

Features:
- Input validation and clear user feedback.
- Multiple rounds per game.
- Random number generation for fairness.
- Main menu for game selection and exit.
"""

import random

def play_guess_number():
    """
    Guess Number Game: User guesses a random number between 1 and 100.
    Provides hints (too high/too low) and counts attempts.
    Allows multiple rounds until the user chooses to stop.
    
    Input:
    - User guesses (integers between 1 and 100).
    
    Output:
    - Hints on whether the guess is too high or too low.
    - Confirmation of correct guess with attempt count.
    - Prompt to play again.
    """
    while True:
        secret = random.randint(1, 100)
        attempts = 0
        print("I'm thinking of a number between 1 and 100...")
        
        while True:
            try:
                guess_input = input("Guess the number: ").strip()
                guess = int(guess_input)
                attempts += 1
                
                if guess < 1 or guess > 100:
                    print("Please guess a number between 1 and 100.")
                    continue
                
                if guess < secret:
                    print("Too low! Try again.")
                elif guess > secret:
                    print("Too high! Try again.")
                else:
                    print(f"Correct! You got it in {attempts} attempts.")
                    break
            except ValueError:
                print("Please enter a valid integer.")
        
        play_again = input("Play again? (y/n): ").lower().strip()
        if play_again != 'y':
            print("Returning to menu...")
            break

def play_rps():
    """
    Rock Paper Scissors Game: Text-based game against a randomized computer opponent.
    Tracks user wins, computer wins, and ties over multiple rounds.
    Allows the user to play until they choose to stop.
    
    Input:
    - User choice (rock, paper, or scissors).
    
    Output:
    - Computer's choice.
    - Result of the round (win, loss, or tie).
    - Updated score.
    - Prompt to play another round.
    """
    user_wins = 0
    computer_wins = 0
    ties = 0
    choices = ['rock', 'paper', 'scissors']
    
    print("Welcome to Rock Paper Scissors! Enter 'rock', 'paper', or 'scissors'.")
    
    while True:
        user_input = input("Enter your choice (rock/paper/scissors): ").lower().strip()
        if user_input not in choices:
            print("Invalid choice. Please enter 'rock', 'paper', or 'scissors'.")
            continue
        
        computer = random.choice(choices)
        print(f"Computer chose: {computer}")
        
        if user_input == computer:
            print("It's a tie!")
            ties += 1
        elif (user_input == 'rock' and computer == 'scissors') or \
             (user_input == 'paper' and computer == 'rock') or \
             (user_input == 'scissors' and computer == 'paper'):
            print("You win this round!")
            user_wins += 1
        else:
            print("Computer wins this round!")
            computer_wins += 1
        
        print(f"Score: You {user_wins} - Computer {computer_wins} - Ties {ties}")
        
        play_again = input("Play another round? (y/n): ").lower().strip()
        if play_again != 'y':
            print("Thanks for playing Rock Paper Scissors!")
            print("Returning to menu...")
            break

def main():
    """
    Main function: Displays the game selection menu and handles user choices.
    Loops until the user selects to exit.
    
    Input:
    - User choice (1, 2, or 3).
    
    Output:
    - Game menu.
    - Calls appropriate game function based on choice.
    - Exit message.
    """
    while True:
        print("\nSelect a game (1-3):")
        print("1. Guess Number Game")
        print("2. Rock Paper Scissors Game")
        print("3. Exit program")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == '1':
            play_guess_number()
        elif choice == '2':
            play_rps()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
