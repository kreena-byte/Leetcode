class Solution(object):
    def removeDuplicates(self, nums):
        i = 2
        for k in range(2,len(nums)):
            if nums[k] == nums[i-2]:
                continue
            else:
                nums[i] = nums[k]
                i += 1
        return i

obj = Solution()
nums = [1, 1, 1, 2, 2, 3]

k = obj.removeDuplicates(nums)

print("New length:", k)
print("Valid elements:", nums[:k])