def linearsearch(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  #return index of target
    return -1  #target not found
#Time Complexity: O(n)

#NOTE: The arr should be sorted for binary search

def binarysearch(arr, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low+high)//2
        if arr[mid] == target:
            return mid  #return index of target
        elif arr[mid] < target:
            low = mid+1
        else:
            high = mid -1
    return -1  #target not found
#Time Complexity: O(log n)
