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


print(symmetric_difference([1, 2, 3], [5, 2, 1, 4]))  # [3, 5, 4]
