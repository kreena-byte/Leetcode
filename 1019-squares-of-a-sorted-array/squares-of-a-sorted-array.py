class Solution(object):
    def sortedSquares(self, nums):
        result = [0] * len(nums)
        a1 = []
        a2 = []
        i = 0
        j = 0
        k = 0
        while i < len(nums):
          if nums[i] >= 0 :
             a1.append(nums[i] ** 2)
             i +=1
          else :
             a2.append(nums[i] ** 2)
             i +=1
        a2.reverse()
        i = 0
        j = 0
        k = 0
        while i < len(a1) and j < len(a2):
            if a1[i] < a2[j]:
                result[k] = a1[i] 
                k +=1
                i +=1
            else :
                result[k] = a2[j] 
                k +=1
                j +=1
        while i < len(a1):
            result[k] = a1[i] 
            k +=1
            i +=1
        while j < len(a2):
            result[k] = a2[j] 
            k +=1
            j +=1   
        return result 