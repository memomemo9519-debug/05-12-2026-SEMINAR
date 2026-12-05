def pattern():
    # Return the sequence names and their associated values.
    sequences = {
        "Short Sequence": 3,
        "Medium Sequence": 2,
        "Long Sequence": 1,
    }
    return sequences


def run():
    print(pattern())


if __name__ == "__main__":
    run()
