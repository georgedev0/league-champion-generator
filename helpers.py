import random
from dictionaries import champions


def get_party_size(prompt):
    #Asks the user for a number of players between 1 and 5.
    #Keeps asking until a valid number is entered, no special charactes are allowed.
    #The entered number is then used as a parameter in get_roles().
    while True:
        try:
            party_size = int(input(prompt))
            if 1 <= party_size <= 5:
                return party_size
            else:
                print('The number must be between 1 and 5. Try again: ')
        except ValueError:
            print('Please enter a valid number of players between 1 and 5: ')


def get_role(prompt):
    # Asks the user for a role using the given prompt text.
    # The prompt parameter lets the caller control what message is shown
    # (e.g. "Enter role 1: " vs "Enter role 2: ").
    # Keeps asking until the user enters a valid role from the champions dict.
    # Returns the validated role as a lowercase string (e.g. "support").
    role = input(prompt).lower()
    while role not in champions:
        print('Please enter a valid role: top, jungle, mid, adc or support.')
        role = input(prompt).lower()
    return role


def get_roles(n):
    # Asks the user to enter n roles, one at a time.
    # Uses a set to track already-entered roles and prevent duplicates.
    # For each valid, non-duplicate role, prints a random champion from that role's list.
    role_dict = {}
    for r in range(n):
        role = get_role(f'Enter role {r + 1}: ')
        while role in role_dict:
            print(f'{role.capitalize()} was already entered. Please choose a different role.')
            role = get_role(f'Enter role {r + 1}: ')
        role_dict[role] = random.choice(champions[role])
    for role, champion_name in role_dict.items(): 
        print(f'{role.capitalize()}: {champion_name.capitalize()}')


def get_full_team():
    # Generates one random champion for every role automatically.
    # No user input needed — iterates over all keys in the champions dict
    # and picks a random champion from each role's list.
    for role, champion_list in champions.items():
        print(f'{role.capitalize()}: {random.choice(champion_list)}')

