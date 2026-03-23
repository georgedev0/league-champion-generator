import random
from dictionaries import champions, party


def get_party_size():
    # Asks the user for a party size and keeps asking until a valid one is entered.
    # .lower() normalizes the input so "Solo" and "SOLO" both work.
    # Returns the validated party size string (e.g. "duo").
    party_size = input('Are you playing solo, duo, trio or full?: ').lower()
    while party_size not in party:
        print('Please enter a valid party size: solo, duo, trio or full.')
        party_size = input('Are you playing solo, duo, trio or full?: ').lower()
    return party_size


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
    role_set = set()
    for r in range(n):
        role = get_role(f'Enter role {r + 1}: ')
        while role in role_set:
            print(f'{role.capitalize()} was already entered. Please choose a different role.')
            role = get_role(f'Enter role {r + 1}: ')
        role_set.add(role)
        print(f'{role.capitalize()}: {random.choice(champions[role])}')


def get_full_team():
    # Generates one random champion for every role automatically.
    # No user input needed — iterates over all keys in the champions dict
    # and picks a random champion from each role's list.
    for role, champion_list in champions.items():
        print(f'{role.capitalize()}: {random.choice(champion_list)}')