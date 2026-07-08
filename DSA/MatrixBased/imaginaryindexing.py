#Imaginary Indexing
nums =[[1,2,3,4],
       [5,6,7,8],
       [9,10,11,12],  
       [13,14,15,16]]
target = 11

def search(nums, target):
    if not nums:
        return False
    m, n = len(nums), len(nums[0])
    low, high = 0, m * n - 1
    while low <= high:
        mid = (low + high) // 2

        #Imaginary indexing to get the value at mid
        mid_value = nums[mid // n][mid % n]
        #This is the key part, we are treating the 2D array as a 1D array by 
        #using mid // n to get the row and mid % n to get the column
        if mid_value == target:
            return True
        elif mid_value < target:
            low = mid + 1
        else:
            high = mid - 1
    return False
