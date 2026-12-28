class Solution(object):
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        max_area = 0
        while left < right :    
            hei = min(height[left],height[right])   
            width = right - left
            area = width * hei
            max_area =max(max_area,area)
            if height[left] < height[right]:
                left +=1
            else :
                right -=1
        return max_area    