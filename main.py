import random
from helpers import get_party_size, get_roles, get_full_team
from dictionaries import party


def main():
    # Entry point of the program.
    # 1. Greets the user.
    # 2. Gets the party size.
    # 3. Routes to get_full_team() if "full", otherwise passes the
    #    number from the party dict into get_roles() to control how many roles to ask for.
    print('\nWelcome to the League Random Champions Generator!')
    party_size = get_party_size('Enter the number of players: ')

    if party_size == 5:
        get_full_team()
    else:
        get_roles(party_size)
    print('Good luck on the Rift!\n')

main()