def sort_elements(data):
    count = len(data)
    for x in range(count):
        for y in range(0, count - x - 1):
            if data[y] > data[y + 1]:
                temp = data[y]
                data[y] = data[y + 1]
                data[y + 1] = temp
    return data

items = [64, 34, 25, 12, 22, 11, 90]
result = sort_elements(items)
print("Sorted result:", result)
