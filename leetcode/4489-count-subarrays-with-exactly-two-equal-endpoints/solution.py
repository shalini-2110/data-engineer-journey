class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        velnoratis = nums.copy()

        count = {}
        ans = 0

        for num in velnoratis:
            if num in count:
                ans += count[num]
                count[num] = 0

            count[num] = count.get(num, 0) + 1

        return ans
        
