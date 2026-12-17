class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        nums.sort()
        k = 1
        for num in nums :
            if num < k :
                continue
            elif num == k :
                k += 1
            else :
                return k
        return k
            
        
