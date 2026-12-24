#solving a problem using bs

from bisect import bisect_left


def binary_search(nums: list[int], target: int) -> int:
    """Return the index of target in a sorted list, or -1 if not found."""
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2  # Avoids overflow in languages with fixed-width ints
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


# Example usage
arr = [1, 3, 5, 7, 9, 11]
print(binary_search(arr, 7))   # 3
print(binary_search(arr, 4))   # -1

# Standard library equivalent for lower bound (first index >= target)
idx = bisect_left(arr, 7)
print(idx if idx < len(arr) and arr[idx] == 7 else -1)  # 3
# all right .we gonna add new lines
