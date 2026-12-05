def observed_items():
    # Read seven observations from the user and return them as a list.
    observations = []
    for _ in range(7):
        observations.append(input("Please enter an observation:\n"))
    return observations


def run_task2():
    print("Counting observations...")
    data = observed_items()

    # Store each distinct observation and its total count as a tuple.
    counts = set()
    for value in data:
        counts.add((value, data.count(value)))

    for value, count in counts:
        print(f"{value} observed {count} times.")


if __name__ == "__main__":
    run_task2()
