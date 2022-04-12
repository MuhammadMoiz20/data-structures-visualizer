
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right)

# Backfill update on 2022-03-10 10:28:00
# Authored by backfill-2022.sh
# Backfill update on 2022-03-12 19:35:00
# Authored by backfill-2022.sh
# Backfill update on 2022-03-16 14:19:04
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 16:23:59
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 20:29:39
# Authored by backfill-2022.sh
# Backfill update on 2022-04-26 17:46:30
# Authored by backfill-2022.sh
# Backfill update on 2022-05-01 12:13:56
# Authored by backfill-2022.sh
