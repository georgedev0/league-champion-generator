# League Random Champion Generator

A CLI tool that randomly assigns League of Legends champions to players based on their selected roles.

## Features

- Supports parties of 1–5 players
- Automatically generates a full team (all 5 roles) when party size is 5
- Lets smaller parties pick specific roles (no duplicates allowed)
- Validates all user input with helpful error messages

## Project Structure

```
league-champion-generator/
├── main.py          # Entry point
├── helpers.py       # Core logic (input handling, role/champion selection)
├── dictionaries.py  # Champion lists by role and party size mappings
```

## Usage

```bash
python main.py
```

You will be prompted to enter the number of players (1–5).

- **Party of 5** — champions are automatically assigned for all roles (Top, Jungle, Mid, ADC, Support).
- **Party of 1–4** — you choose which roles to fill, one at a time. Duplicate roles are not allowed.

### Example

```
Welcome to the League Random Champions Generator!
Enter the number of players: 3
Enter role 1: mid
Mid: Zoe
Enter role 2: adc
Adc: Jinx
Enter role 3: support
Support: Thresh
Good luck on the Rift!
```

## Valid Roles

| Role    | Description      |
|---------|------------------|
| top     | Top lane         |
| jungle  | Jungle           |
| mid     | Mid lane         |
| adc     | Bot lane carry   |
| support | Bot lane support |

## Requirements

- Python 3.x
- No external dependencies
