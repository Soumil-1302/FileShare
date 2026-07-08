#Selection Sort
def selectionsort(self, nums):
    n = len(nums)

    for i in range(n):
        min_index = i
        for j in range(i+1,n):
            if nums[j]<nums[min_index]:
                min_index = j
        nums[i],nums[min_index] = nums[min_index],nums[i]
    return nums
#Time Complexity: O(n^2)    
#Space Complexity: O(1)


'''
1st loop
3 2 8 1 7 6 4
1 2 8 3 7 6 4
2nd loop
1 2 8 3 7 6 4
1 2 8 3 7 6 4
3rd loop
1 2 8 3 7 6 4
1 2 8 3 7 6 4
4th loop
1 2 8 3 7 6 4
1 2 3 8 7 6 4
5th loop
1 2 3 8 7 6 4
1 2 3 4 7 6 8
6th loop
1 2 3 4 7 6 8
1 2 3 4 6 7 8
7th loop
1 2 3 4 6 7 8
1 2 3 4 6 7 8

'''