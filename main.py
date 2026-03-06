import random

# Function to play a single round of the game
def play_round():
    # Initialize player and dealer scores
    player_score = 0
    dealer_score = 0

    # Player's turn
    while True:
        # Ask if the player wants to take another card
        player_choice = input("Do you want to take another card? (yes/no): ").strip()

        if player_choice == "yes":
            # Draw a random card (between 2 and 11)
            card = random.randint(2, 11)
            player_score += card
            print(f"You drew a {card}. Your total score is now {player_score}. ")

            # If the player's score exceeds 21, they bust
            if player_score > 21:
                print("You busted! Your score exceeded 21.")
                return False  # Player loses (busted)
        
        elif player_choice == "no": 
            break  # Player stops drawing cards
        else:
            print("Invalid input. Please answer with 'yes' or 'no'.")

    # Dealer's turn
    while dealer_score < 16:
        card = random.randint(2, 11)
        dealer_score += card
        print(f"The dealer drew a {card}. The dealer's total score is now {dealer_score}.")

        # If the dealer's score exceeds 21, they bust
        if dealer_score > 21:
            print("The dealer busted! You win!")
            return True # Player wins

    print(f"The dealer's final score is {dealer_score}.")

    # Determine the winner
    if dealer_score > 21:
        print("The dealer busted! You win!")
        return True  # Player wins
    elif player_score > dealer_score:
        print(f"You win! Your score is {player_score}, and the dealer's score is {dealer_score}.")
        return True  # Player wins
    elif player_score < dealer_score:
        print(f"You lose! Your score is {player_score}, and the dealer's score is {dealer_score}.")
        return False  # Player loses
    else:
        print(f"It's a tie! Your score is {player_score}, and the dealer's score is {dealer_score}.")
        return None  # Tie

# Welcome message
def main():
    # Display welcome message at the top
    print("Welcome to Luigi's Blackjack Game of 21!")
    print("=========================================")
    print("May the odds ever be in your favor!")
    print("Remember: The goal is to get as close to 21 as possible without going over.")

    # Initialize wins and losses
    wins = 0
    losses = 0

    # Start the game loop
    while True:
        print("\n--- New Round ---")

        # Call play_round() and store the results (True, False, or None)
        result = play_round()

        # Update wins or losses based on the result
        if result is True:
            wins += 1
        elif result is False:
            losses += 1

        # Display current score
        print(f"Current score - Wins: {wins}, Losses: {losses}")

        # Ask if the player wants to play again
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()

        if play_again == "no":
            # End the game and display the final score
            print(f"\nFinal score - Wins: {wins}, Losses: {losses}")
            print("Thanks for playing...Better luck next time!")
            break  # Exit the game loop

# Start the game
if __name__ == "__main__":
    main()  # Call the main function to begin the game
