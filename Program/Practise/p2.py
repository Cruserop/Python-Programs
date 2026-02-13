import random

def gameWin(comp, you):
    if comp == you:
        return None
    if (comp == 's' and you == 'w') or \
       (comp == 'w' and you == 'g') or \
       (comp == 'g' and you == 's'):
        return False
    else:
        return True

print("Welcome to Snake-Water-Gun Game!")
print("Choices: Snake(s), Water(w), Gun(g)")

while True:
    comp = random.choice(['s', 'w', 'g'])
    you = input("\nYour Turn (s/w/g): ").lower()

    if you not in ['s', 'w', 'g']:
        print("Invalid input! Please choose 's', 'w', or 'g'.")
        continue

    result = gameWin(comp, you)

    print(f"Computer chose: {comp}")
    print(f"You chose: {you}")

    if result is None:
        print("It's a tie. Try again!")
    elif result:
        print("You Win!")
        break
    else:
        print("You Lose. Try again!")