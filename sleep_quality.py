"""Calculate and categorize sleep quality scores for multiple users."""


def get_float(prompt, minimum, maximum):
    """Read a finite number in the inclusive range, retrying invalid input."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number (for example, 7.5).")
            continue

        # This range check also rejects NaN and infinity.
        if minimum <= value <= maximum:
            return value

        print(f"Please enter a number from {minimum:g} to {maximum:g}.")


def get_user_name():
    """Ask for a name, or return None when the user chooses to finish."""
    name = input("\nUser name (or 'q' to finish): ").strip()
    if name.lower() == "q":
        return None
    return name or "User"


def get_sleep_data():
    """Collect validated sleep hours and self-rating."""
    hours = get_float("Hours slept (0-24): ", 0, 24)
    rating = get_float("Sleep rating (1-5): ", 1, 5)
    return hours, rating


def calculate_score(hours, rating):
    """Return a score from 0 to 100 using sleep duration and self-rating."""
    hours_score = min(hours / 8, 1) * 100
    rating_score = rating / 5 * 100
    return (hours_score + rating_score) / 2


def categorize(score):
    """Convert a numeric score into a human-readable category."""
    if score >= 80:
        return "Good"
    if score >= 60:
        return "Fair"
    return "Needs improvement"


def display_result(name, hours, rating, score):
    """Print one user's measurements, score, and category."""
    print(
        f"{name}: {hours:.1f} hours, rating {rating:.1f}/5, "
        f"score {score:.1f}/100 — {categorize(score)}"
    )


def run_calculator():
    """Run the interactive calculator for multiple users."""
    print("Sleep Quality Score Calculator")
    print("Enter sleep hours and a sleep rating from 1 (poor) to 5 (excellent).")

    while True:
        name = get_user_name()
        if name is None:
            break

        hours, rating = get_sleep_data()
        score = calculate_score(hours, rating)
        display_result(name, hours, rating, score)

    print("Thanks for using the calculator!")


def main():
    """Program entry point."""
    run_calculator()


if __name__ == "__main__":
    main()
