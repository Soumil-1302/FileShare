#Merge Sort
def mergesort(self, nums):
    if len(nums) <= 1:
        return nums

    mid = len(nums) // 2
    left_half = self.mergesort(nums[:mid])
    right_half = self.mergesort(nums[mid:])

    return self.merge(left_half, right_half)
def merge(self, left, right):
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged

# Time Complexity: O(n log n)
# Space Complexity: O(n)
