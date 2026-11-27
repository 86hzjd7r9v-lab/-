"""Calculate and categorize sleep quality scores for multiple users."""


def get_float(prompt, minimum, maximum):
    """Read a number within the inclusive range, retrying invalid input."""
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Please enter a value from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def calculate_score(hours, rating):
    """Return a score from 0 to 100 using sleep duration and self-rating."""
    hours_score = min(hours / 8, 1) * 100  # Eight or more hours earns full marks.
    rating_score = rating / 5 * 100        # Rating is on a 1-to-5 scale.
    return (hours_score + rating_score) / 2


def categorize(score):
    if score >= 80:
        return "Good"
    if score >= 60:
        return "Fair"
    return "Needs improvement"


def main():
    print("Sleep Quality Score Calculator")
    print("Enter sleep hours and a sleep rating from 1 (poor) to 5 (excellent).")

    while True:
        name = input("\nUser name (or 'q' to finish): ").strip()
        if name.lower() == "q":
            break
        if not name:
            name = "User"

        hours = get_float("Hours slept (0-24): ", 0, 24)
        rating = get_float("Sleep rating (1-5): ", 1, 5)
        score = calculate_score(hours, rating)

        print(f"{name}: score {score:.1f}/100 — {categorize(score)}")

    print("Thanks for using the calculator!")


if __name__ == "__main__":
    main()
