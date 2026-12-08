def search_val(items, start, end, target):
    if end >= start:
        middle_idx = (end + start) // 2
        if items[middle_idx] == target:
            return middle_idx
        elif items[middle_idx] > target:
            return search_val(items, start, middle_idx - 1, target)
        else:
            return search_val(items, middle_idx + 1, end, target)
    else:
        return -1

# Array for testing
vals = [2, 3, 4, 10, 40]
key = 10

found_at = search_val(vals, 0, len(vals) - 1, key)

if found_at != -1:
    print("Found at:", found_at)
else:
    print("Not found")
