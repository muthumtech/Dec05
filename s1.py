import datetime


def greet_user(name: str) -> str:
    """Return a personalized greeting with the current time."""
    current_hour = datetime.datetime.now().hour
    if current_hour < 12:
        time_of_day = "morning"
    elif current_hour < 18:
        time_of_day = "afternoon"
    else:
        time_of_day = "evening"

    return f"Good {time_of_day}, {name}!"


def calculate_average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)


def main():
    # 1. Greeting example
    # 2. Greeting example
    user_name = "Alex"
    print(greet_user(user_name))

    # 2. List & calculation example
    scores = [88.5, 92.0, 79.5, 95.0]
    avg_score = calculate_average(scores)
    print(f"Scores: {scores}")
    print(f"Average score: {avg_score:.2f}")


# Standard Python entry point
if __name__ == "__main__":
    main()
