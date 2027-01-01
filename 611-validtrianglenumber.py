class Solution(object):
    def triangleNumber(self, nums):
       nums.sort()
       count = 0
       for i in range(len(nums)-1,1,-1):
          left = 0
          right = i - 1
          while left < right :
            total = nums[left] + nums[right]
            if total > nums[i]:
                count += right - left # counts all valid triangles at once instead of counting just one
                right -= 1
            else:
                left += 1
       return count
object = Solution()
nums = [2,2,3,4]
answer = object.triangleNumber(nums)
print("Number of valid triangles:",answer)