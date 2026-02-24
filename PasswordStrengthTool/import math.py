import math
import itertools
from zxcvbn import zxcvbn


# ---------------- PASSWORD ANALYZER ----------------

def calculate_entropy(password):
    charset = 0
    if any(c.islower() for c in password):
        charset += 26
    if any(c.isupper() for c in password):
        charset += 26
    if any(c.isdigit() for c in password):
        charset += 10
    if any(not c.isalnum() for c in password):
        charset += 32

    if charset == 0:
        return 0

    return round(len(password) * math.log2(charset), 2)


def analyze_password():
    password = input("Enter password: ")
    result = zxcvbn(password)

    print("\nScore:", result['score'], "/4")
    print("Crack Time:",
          result['crack_times_display']['offline_slow_hashing_1e4_per_second'])
    print("Entropy:", calculate_entropy(password), "bits")


# ---------------- WORDLIST GENERATOR ----------------

def generate_wordlist():
    name = input("Name: ")
    pet = input("Pet: ")
    birth = input("Birth Year: ")

    words = [name, pet, birth]
    patterns = ["123", "!", "2024"]

    wordlist = set()

    for word in words:
        wordlist.add(word)
        wordlist.add(word.lower())
        wordlist.add(word.upper())

        for p in patterns:
            wordlist.add(word + p)

    for combo in itertools.permutations(words, 2):
        wordlist.add("".join(combo))

    with open("cli_wordlist.txt", "w") as f:
        for w in wordlist:
            f.write(w + "\n")

    print("Wordlist saved as cli_wordlist.txt")


# ---------------- MENU ----------------

def main():
    while True:
        print("\n1. Analyze Password")
        print("2. Generate Wordlist")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            analyze_password()
        elif choice == "2":
            generate_wordlist()
        elif choice == "3":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
