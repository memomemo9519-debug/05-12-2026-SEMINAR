def observed_items():
    # Read five observations from the user and return them as a list.
    observations = []
    for _ in range(5):
        observations.append(input("Please enter an observation:\n"))
    return observations


def remove_observations(observations):
    # Keep asking until the user chooses not to remove any more observations.
    while input("\nDo you wish to remove an observation (yes/no)?\n").strip().lower() == "yes":
        observation = input("\nWhat observation do you wish to remove?\n")
        if observation in observations:
            observations.remove(observation)
            print("Done!")
        else:
            print("Observation not found.")


def run_task3():
    print("Counting observations...")
    observations = observed_items()
    remove_observations(observations)

    print("\nObservations:")
    # Sorting distinct names keeps the output ordered without repeating entries.
    for observation in sorted(set(observations)):
        print(f"{observation} observed {observations.count(observation)} times")


if __name__ == "__main__":
    run_task3()