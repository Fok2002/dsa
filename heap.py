#here heap code happy new year 2026 is gg
import heapq


def peek_min(heap: list) -> object:
    """Return the smallest element in O(1) without removing it."""
    if not heap:
        raise IndexError("peek from empty heap")
    return heap[0]


def heap_search(heap: list, target: object) -> bool:
    """Linear scan for an arbitrary target in a heap: O(n) time."""
    return target in heap


def heap_search_index(heap: list, target: object) -> int:
    """Return the first index of target in the heap array, or -1 if absent."""
    for i, value in enumerate(heap):
        if value == target:
            return i
    return -1


# Example usage
data = [15, 3, 9, 1, 20, 7]
heapq.heapify(data)

print("Min:", peek_min(data))                  # 1
print("Has 9:", heap_search(data, 9))            # True
print("Index of 9:", heap_search_index(data, 9))
print("Has 99:", heap_search(data, 99))          # False
#xyza