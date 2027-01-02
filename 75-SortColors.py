class Solution(object):
    def sortColors(self, nums):
        high = len(nums) - 1
        low = 0
        mid = 0
        while high >= mid :
            if nums[mid] == 0:
                nums[mid] , nums[low] = nums[low] , nums[mid]
                low += 1
                mid += 1
            elif nums[mid] == 1:
                mid += 1
            else :
                nums[mid] , nums[high] = nums[high] , nums[mid]
                high -= 1
        return nums
object = Solution()
nums = [2,0,2,1,1,0]
answer = object.sortColors(nums)
print("The Sorted array: ",answer)