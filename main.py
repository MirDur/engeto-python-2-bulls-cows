"""
main.py: druhý projekt do Engeto Online Python Akademie
author: Miroslav Ďuriš
email: miroslav.duris.cze@gmail.com
discord: miroslav_duris

Popis:
Tento program simuluje hru Bulls & Cows. Počítač vygeneruje tajné 4místné číslo
(číslice se neopakují a nezačíná nulou). Hráč se snaží číslo uhodnout.
Program mu po každém pokusu řekne počet:
- Bulls (správné číslo na správné pozici)
- Cows (správné číslo na špatné pozici)
"""

import random
import time


SEPARATOR = "-" * 47
NUM_DIGITS = 4


def print_welcome_message():
    """Vypíše úvodní text hry."""
    print("Hi there!")
    print(SEPARATOR)
    print(f"I've generated a random {NUM_DIGITS} digit number for you.")
    print("Let's play a bulls and cows game.")
    print(SEPARATOR)


def generate_secret_number(length):
    """
    Vygeneruje unikátní tajné číslo o zadané délce.
    """
    digits = list("0123456789")
    random.shuffle(digits)
    if digits[0] == '0':
        digits[0], digits[1] = digits[1], digits[0]
    return "".join(digits[:length])


def get_bulls_and_cows(secret, guess):
    """
    Vrátí počet bulls (přesná shoda) a cows (shoda čísla, ale jiná pozice).
    """
    bulls = 0
    cows = 0
    for i in range(len(secret)):
        if guess[i] == secret[i]:
            bulls += 1
        elif guess[i] in secret:
            cows += 1
    return bulls, cows


def validate_input(guess, length):
    """
    Ověří validitu vstupu. Vrací seznam chyb.
    """
    errors = []
    if not guess.isdigit():
        errors.append("Input must be a number.")
    if len(guess) != length:
        errors.append(f"Input must have exactly {length} digits.")
    if len(set(guess)) != len(guess):
        errors.append("Input must contain unique digits.")
    if guess.startswith('0'):
        errors.append("Input cannot start with zero.")
    return errors


def print_statistics(stats):
    """
    Vypíše závěrečné statistiky zarovnané do tabulky.
    """
    if not stats:
        print("No games finished.")
        return

    print("\nGame Statistics:")
    print(f"{'Games played:':<14} {len(stats)}")
    print(f"{'Best score:':<14} {min(stats)}")
    
    avg_guesses = sum(stats) / len(stats)
    print(f"{'Average:':<14} {avg_guesses:.1f}")


def play_one_round(secret_number):
    """
    Řídí průběh jedné hry. Vrací (počet_pokusů, doba_trvání).
    """
    start_time = time.time()
    attempts = 0

    while True:
        guess = input("Enter a number: ")
        errors = validate_input(guess, len(secret_number))
        if errors:
            for error in errors:
                print(error)
            print(SEPARATOR)
            continue

        attempts += 1
        bulls, cows = get_bulls_and_cows(secret_number, guess)

        suffix_bull = "s" if bulls != 1 else ""
        suffix_cow = "s" if cows != 1 else ""
        print(f"{bulls} bull{suffix_bull}, {cows} cow{suffix_cow}")
        print(SEPARATOR)

        if bulls == len(secret_number):
            duration = time.time() - start_time
            print("Correct, you've guessed the right number")
            print(f"in {attempts} guesses!")
            print(f"Time: {duration:.2f} seconds")
            print(SEPARATOR)
            return attempts, duration


def play_game():
    """
    Hlavní smyčka programu. Řídí tok celé aplikace.
    """
    print_welcome_message()

    game_stats = []

    while True:
        secret = generate_secret_number(NUM_DIGITS)
        attempts, duration = play_one_round(secret)
        game_stats.append(attempts)

        next_game = input("Do you want to play again? (y/n): ").lower()
        if next_game != 'y':
            break

    print_statistics(game_stats)


if __name__ == "__main__":
    play_game()