#Lower Bound
#Gives the index of the first element in the 
# orted array which is greater than or equal to the target
def lowerbound(arr, target):
    low = 0
    high = len(arr) - 1
    ans = -1
    while low <= high:
        mid = (low+high)//2
        if arr[mid] >= target:
            ans,high = mid, mid - 1
        else:
            low = mid + 1
    return ans  #returns index of lower bound, -1 if not found