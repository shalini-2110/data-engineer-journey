class Solution:
    def minimumDifference(self, nums: list[int], k: int) -> int:
        nums.sort()
        mini = float('inf')
        for i in range(len(nums) - k+1) :
            diff = nums[i+k-1] - nums[i]
            mini = min(mini,diff)
        return mini

        
