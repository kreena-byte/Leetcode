class Solution(object):
    def removeDuplicates(self, nums):
        om = 0
        k = 1
        cm = 1
        while om < cm and cm < len(nums):
            if nums[cm] == nums[om]:
                cm += 1
            elif nums[cm] != nums[om]:
                k = k + 1
                om +=1
                nums[om] = nums[cm]
                cm +=1 
        return om + 1
        