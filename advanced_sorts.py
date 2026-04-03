def partition(arr, low, high, stats):
    pivot = arr[high]
    stats['copies'] += 1
    i = low - 1
    
    for j in range(low, high):
        stats['comparisons'] += 1
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            stats['copies'] += 3
            
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    stats['copies'] += 3
    return i + 1

def quicksort(arr, low, high, stats):
    if low < high:
        pi = partition(arr, low, high, stats)
        quicksort(arr, low, pi - 1, stats)
        quicksort(arr, pi + 1, high, stats)

def quickselect(arr, low, high, k, stats):
    if low <= high:
        pi = partition(arr, low, high, stats)
        if pi == k:
            return arr[pi]
        elif pi > k:
            return quickselect(arr, low, pi - 1, k, stats)
        else:
            return quickselect(arr, pi + 1, high, k, stats)
    return None