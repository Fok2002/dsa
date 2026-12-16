from math import isqrt


def symmetric_difference(*arrays):
    counts = {}
    order = []

    for array in arrays:
        seen_in_array = set()

        for item in array:
            if item in seen_in_array:
                continue

            seen_in_array.add(item)
            if item not in counts:
                counts[item] = 0
                order.append(item)
            counts[item] += 1

    return [item for item in order if counts[item] % 2 == 1]


def is_perfect_square(number):
    if number < 0:
        return False

    root = isqrt(number)
    return root * root == number


def list_length(items):
    """Count items without calling len()."""
    count = 0
    for _ in items:
        count += 1
    return count


def append_without_builtin(items, value):
    """Return a new list with value added at the end."""
    return items + [value]


def insert_without_builtin(items, index, value):
    """Return a new list with value inserted at index, clamping out-of-range indices."""
    length = list_length(items)

    if index < 0:
        index += length
        if index < 0:
            index = 0
    elif index > length:
        index = length

    return items[:index] + [value] + items[index:]


def remove_without_builtin(items, value):
    """Return a new list without the first match; raise ValueError if absent."""
    index = 0
    for item in items:
        if item == value:
            return items[:index] + items[index + 1:]
        index += 1

    raise ValueError(f"{value!r} is not in list")


def find_without_builtin(items, value):
    """Return the first matching index, or -1 if value is absent."""
    index = 0
    for item in items:
        if item == value:
            return index
        index += 1
    return -1


def reverse_without_builtin(items):
    """Return a new list with the items in reverse order."""
    reversed_items = items[:]
    left = 0
    right = list_length(reversed_items) - 1

    while left < right:
        reversed_items[left], reversed_items[right] = (
            reversed_items[right],
            reversed_items[left],
        )
        left += 1
        right -= 1

    return reversed_items


print(symmetric_difference([1, 2, 3], [5, 2, 1, 4]))  # [3, 5, 4]
