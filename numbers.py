from collections import Counter


def sum_numbers(numbers: list[float]) -> float:
    """Return the sum of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate sum of an empty list.")
    return sum(numbers)


def average_numbers(numbers: list[float]) -> float:
    """Return the arithmetic mean (average) of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of an empty list.")
    return sum(numbers) / len(numbers)


def median_and_mode(numbers: list[float]) -> tuple[float, list[float]]:
    """
    Return a tuple of (median, modes) for a list of numbers.

    - median: middle value when sorted (average of two middle values for even length).
    - modes: list of most frequent value(s) (handles ties / multiple modes).
    """
    if not numbers:
        raise ValueError("Cannot calculate median and mode of an empty list.")

    # 1. Calculate median
    sorted_nums = sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2

    if n % 2 == 1:
        median = float(sorted_nums[mid])
    else:
        median = (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

    # 2. Calculate mode(s)
    counts = Counter(numbers)
    max_freq = max(counts.values())
    modes = [val for val, freq in counts.items() if freq == max_freq]

    return median, modes


if __name__ == "__main__":
    sample = [4, 2, 7, 2, 9, 4, 2]

    total = sum_numbers(sample)
    mean = average_numbers(sample)
    median, modes = median_and_mode(sample)

    print(f"Numbers: {sample}")
    print(f"Sum:     {total}")
    print(f"Average: {mean:.2f}")
    print(f"Median:  {median}")
    print(f"Mode(s): {modes}")