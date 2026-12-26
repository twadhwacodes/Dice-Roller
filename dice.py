import random


def roll_counts(num_rolls: int) -> dict[int, int]:
    """Roll a 6-sided die num_rolls times and return face counts."""
    counts = {face: 0 for face in range(1, 7)}
    for _ in range(num_rolls):
        roll = random.randint(1, 6)
        counts[roll] += 1
        print(f"Dice:- {roll}")
    return counts


def print_summary(counts: dict[int, int], total_rolls: int) -> None:
    """Print per-face counts and percentages."""
    if total_rolls <= 0:
        return
    print("-" * 75)
    for face in range(1, 7):
        count = counts[face]
        pct = (count / total_rolls) * 100
        print(f"Count of {face} is :- {count} ({pct:.1f}%)")


def roll_until_target(target: int) -> int:
    """Roll until target (1-6) appears; return number of attempts."""
    attempts = 0
    while True:
        attempts += 1
        roll = random.randint(1, 6)
        print(f"Attempt {attempts}: {roll}")
        if roll == target:
            return attempts


def main() -> None:
    print("Welcome to roll the dice")
    print("-" * 75)
    print("Roll a set number of times, or roll until you hit a target number.")

    while True:
        try:
            k = int(input("How many times do you want to roll? (0 to skip):- "))
            if k >= 0:
                break
            print("Enter 0 or a positive number.")
        except ValueError:
            print("Please enter a valid integer.")

    counts = roll_counts(k)
    print_summary(counts, k)

    target_input = input(
        "Roll until a specific number (1-6), or press Enter to skip:- "
    ).strip()
    if target_input:
        try:
            target = int(target_input)
            if 1 <= target <= 6:
                attempts = roll_until_target(target)
                print(f"Hit {target} in {attempts} roll(s)!")
            else:
                print("Target must be between 1 and 6.")
        except ValueError:
            print("Skipped target roll (invalid number).")


if __name__ == "__main__":
    main()
