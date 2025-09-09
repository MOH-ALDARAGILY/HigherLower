from random import choice
from art import logo, vs
from game_data import data


# Generate random enemy
def generate_enemy():
    enemy = choice(data)
    data.remove(enemy)
    return enemy


# Return the description of an enemy
def description(enemy):
    return f"{enemy["name"]}, {enemy["description"]}, {enemy["country"]}"


def check_guess(_guess, enemy1_followers, enemy2_followers):
    # First enemy has more followers
    if enemy1_followers > enemy2_followers:
        return _guess == "a"
    # Second enemy has more followers
    elif enemy1_followers < enemy2_followers:
        return _guess == "b"
    # Special case - A tie
    else:
        return True


# Defines the game
def higher_lower():
    print(logo)
    enemy1 = generate_enemy()
    # Initial score
    score = 0
    is_correct_guess = True
    # Loop till user chooses wrong
    while is_correct_guess:

        enemy2 = generate_enemy()

        enemy1_description = description(enemy1)
        enemy2_description = description(enemy2)

        print(f"Compare A: {enemy1_description}")
        print(vs)
        print(f"Against B: {enemy2_description}")

        guess = input("Who has more followers? Type \"A\" or \"B\": ").lower()

        # Check for invalid inputs
        if guess != "a" and guess != "b":
            print(f"Invalid input!. Final score: {score}")
            break

        is_correct_guess = check_guess(guess, enemy1["follower_count"], enemy2["follower_count"])

        if is_correct_guess:
            score += 1
            print(f"That's correct! Current score {score}")

            # The second enemy becomes the first one for the next round
            if guess == "b":
                enemy1 = enemy2

        else:
            print(f"Sorry, that's wrong. final score: {score}")

        # Special case - The list is empty (User guessed all right :O)
        if not data:
            print(f"Wow! Impressive! Final score: {score}")
            break
