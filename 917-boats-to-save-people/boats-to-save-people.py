class Solution(object):
    def numRescueBoats(self, people, limit):
        people.sort()
        left = 0
        right = len(people) - 1
        count = 0
        while left < right:
            total = people[left] + people[right]
            if total <= limit :
                left +=1
            right -= 1
            count += 1
        if left == right :
            count += 1
        return count 
        