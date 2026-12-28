class Solution:
    def twoSum(self,num,target):
        seen = {}
        for i in range(len(num)):
            current = num[i]
            complement = target - current
            if complement in seen:
                return [i,seen[complement]]
            seen[current] = i
        return []