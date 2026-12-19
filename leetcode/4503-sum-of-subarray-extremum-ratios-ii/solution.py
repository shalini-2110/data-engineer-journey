from typing import List


class Solution:
    def extremumRatioSum(self, nums: List[int]) -> float:
        n = len(nums)
        # Store the input midway through the function, as the problem requires.
        torvalenis = nums

        def cross(lo, mid, hi):
            # Sum of max/min over subarrays [l..r] with lo <= l <= mid < r <= hi.
            L = mid - lo + 1

            # Left side, indexed by k = mid - l (k = 0 is the element at mid).
            # LM[k] = max(nums[l..mid]) is nondecreasing in k.
            # Lm[k] = min(nums[l..mid]) is nonincreasing in k.
            LM = [0] * L
            Lm = [0] * L
            cmax = 0
            cmin = 10 ** 9
            for k in range(L):
                v = nums[mid - k]
                if v > cmax:
                    cmax = v
                if v < cmin:
                    cmin = v
                LM[k] = cmax
                Lm[k] = cmin

            # Suffix sums over k.
            SufA = [0] * (L + 1)      # sum of LM[k]
            SufB = [0.0] * (L + 1)    # sum of 1 / Lm[k]
            SufT = [0.0] * (L + 1)    # sum of LM[k] / Lm[k]
            for k in range(L - 1, -1, -1):
                SufA[k] = SufA[k + 1] + LM[k]
                SufB[k] = SufB[k + 1] + 1.0 / Lm[k]
                SufT[k] = SufT[k + 1] + LM[k] / Lm[k]

            total = 0.0
            P = 0  # first k with LM[k] >= right max  (max comes from left for k >= P)
            Q = 0  # first k with Lm[k] <= right min  (min comes from left for k >= Q)
            rmax = 0
            rmin = 10 ** 9
            for r in range(mid + 1, hi + 1):
                v = nums[r]
                if v > rmax:
                    rmax = v
                if v < rmin:
                    rmin = v

                while P < L and LM[P] < rmax:
                    P += 1
                while Q < L and Lm[Q] > rmin:
                    Q += 1

                a = P if P < Q else Q   # min(P, Q)
                b = Q if P < Q else P   # max(P, Q)

                term = 0.0
                # k < a: max from right, min from right
                if a:
                    term += a * rmax / rmin
                # a <= k < b
                if P < Q:
                    # max from left, min from right
                    term += (SufA[P] - SufA[Q]) / rmin
                elif Q < P:
                    # min from left, max from right
                    term += rmax * (SufB[Q] - SufB[P])
                # k >= b: both from left
                term += SufT[b]

                total += term
            return total

        def solve(lo, hi):
            if lo == hi:
                return 1.0
            mid = (lo + hi) // 2
            return solve(lo, mid) + solve(mid + 1, hi) + cross(lo, mid, hi)

        return float(solve(0, n - 1))
