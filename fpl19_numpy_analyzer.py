import numpy as np


def main():
    n = int(input().strip())
    numbers = list(map(int, input().split()))

    if not (2 <= n <= 100) or len(numbers) != n:
        print("Invalid Input")
        return

    arr = np.array(numbers)

    odd_index_elements = arr[1::2]
    added_array = arr + 5

    print(f"Maximum: {np.max(arr)}")
    print(f"Minimum: {np.min(arr)}")
    print(f"Mean: {np.mean(arr):.2f}")
    print(f"Elements at Odd Indices: {odd_index_elements}")
    print(f"Array After Adding 5: {added_array}")


if __name__ == "__main__":
    main()