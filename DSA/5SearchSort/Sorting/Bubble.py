#Bubble Sort
def bubblesort(self, nums):
        n = len(nums)

        for i in range(n):
            isSwap = False
            for j in range(n-i-1):
                if nums[j]>nums[j+1]:
                    nums[j],nums[j+1] = nums[j+1],nums[j]
                    isSwap =True
            if isSwap == False:
                break
        return nums
#Time Complexity: O(n^2)
#Space Complexity: O(1)


'''
1st loop
3 2 8 1 7 6 4
2 3 8 1 7 6 4
2 3 1 8 7 6 4
2 3 1 7 8 6 4
2 3 1 7 6 8 4
2 3 1 7 6 4 8
2nd loop
2 1 3 7 6 4 8
2 1 3 6 7 4 8
2 1 3 6 4 7 8
3rd loop
2 1 3 4 6 7 8
4th loop
1 2 3 4 6 7 8

'''