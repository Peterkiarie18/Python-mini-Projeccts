import random

# A list representing the chambers of a revolver.
# It's a list with 6 items, to represent 6 chambers.
chambers = ['empty'] * 6

while True:
    try:
        # Ask the user for the number of bullets they want to load.
        bullets = int(input("How many bullets do you want to load? (1-5): "))

        # Validate that the input is within the acceptable range.
        if 1 <= bullets <= 5:
            break
        else:
            print("Please enter a number between 1 and 5.")
    except ValueError:
        # Handle cases where the input is not a valid number.
        print("Invalid input. Please enter a number.")

# Randomly place the bullets in the chambers.
bullet_positions = random.sample(range(6), bullets)
for pos in bullet_positions:
    chambers[pos] = 'loaded'

# The cylinder is spun, which is already handled by the random placement.
print("\n...The cylinder spins...")

while True:
    input("Press Enter to pull the trigger... ")

    # Check if there are any chambers left.
    if not chambers:
        print("Click. The gun is out of bullets. The game is over.")
        break

    # Pop (remove) the first chamber from the list to simulate firing.
    result = chambers.pop(0)

    print(f"Click. The chamber is... {result}!")

    # Check if the bullet was fired.
    if result == 'loaded':
        print("\nGame over.")
        break
