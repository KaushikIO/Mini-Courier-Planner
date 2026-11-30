"""Parcel sorting algorithms used by Mini-Courier Planner."""
from copy import deepcopy


def _key(parcel):
    # Lower priority number means more urgent; earlier deadline breaks ties.
    return (parcel["priority"], parcel["deadline"], parcel["parcel_id"])


def merge_sort(parcels):
    """Return a new list sorted by priority, deadline, then parcel ID. O(n log n)."""
    items = deepcopy(parcels)
    if len(items) <= 1:
        return items
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if _key(left[i]) <= _key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    return result + left[i:] + right[j:]


def insertion_sort(parcels):
    """Return a new list sorted using insertion sort. O(n^2) worst case."""
    items = deepcopy(parcels)
    for i in range(1, len(items)):
        current, j = items[i], i - 1
        while j >= 0 and _key(items[j]) > _key(current):
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return items
