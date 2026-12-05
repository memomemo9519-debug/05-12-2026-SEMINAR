def short_pattern():
    # Return the short pattern and its occurrence count.
    pattern = {"sequence": "101", "occurrences": 5}
    return pattern


def medium_pattern():
    # Return the medium pattern and its occurrence count.
    pattern = {"sequence": "111000", "occurrences": 25}
    return pattern


def long_pattern():
    # Return the long pattern and its occurrence count.
    pattern = {"sequence": "1100110011001100", "occurrences": 50}
    return pattern


def run_task3():
    print("Analysing patterns...")
    patterns = {
        "short sequence": short_pattern(),
        "medium sequence": medium_pattern(),
        "long sequence": long_pattern(),
    }

    # Display each pattern name and its details.
    for name, details in patterns.items():
        print(f"{name}: {details}")


if __name__ == "__main__":
    run_task3()