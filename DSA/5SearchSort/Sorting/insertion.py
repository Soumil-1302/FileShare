#Insertion Sort
def insertionsort(self, nums):
    n = len(nums)

    for i in range(1,n):
        key = nums[i]
        j = i-1

        while j>=0 and nums[j]>key:
            nums[j+1] = nums[j]
            j-=1
        nums[j+1] = key
    return nums
#Time Complexity: O(n^2)
#Space Complexity: O(1)
'''
Why do we use insertion sort?
Insertion sort is efficient for small data sets and partially sorted arrays.
It is also an in-place sorting algorithm, meaning it does not require additional
space for another array. Insertion sort is often used as a building block for more
complex sorting algorithms, such as Timsort, which is used in Python's built-in sorting functions.
'''

'''
1st loop
3 2 8 1 7 6 4
2 3 8 1 7 6 4

2nd loop
2 3 8 1 7 6 4
2 3 8 1 7 6 4

3rd loop
2 3 8 1 7 6 4
1 2 3 8 7 6 4

4th loop
1 2 3 8 7 6 4
1 2 3 7 8 6 4

5th loop
1 2 3 7 8 6 4
1 2 3 6 7 8 4

6th loop
1 2 3 6 7 8 4
1 2 3 4 6 7 8

'''