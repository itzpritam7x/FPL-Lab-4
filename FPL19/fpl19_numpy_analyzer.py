import numpy as np


def main():
    n = int(input().strip())
    elements = list(map(int, input().split()))
    arr = np.array(elements[:n], dtype=int)

    max_val = int(np.max(arr))
    min_val = int(np.min(arr))
    mean_val = float(np.mean(arr))
    odd_indexed = arr[1::2]
    added_five = arr + 5

    print(f"Maximum: {max_val}")
    print(f"Minimum: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Odd-Index Elements: {odd_indexed.tolist()}")
    print(f"Array + 5: {added_five.tolist()}")


if __name__ == "__main__":
    main()
