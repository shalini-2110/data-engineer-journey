class Solution:
    def maxScore(self, events: list[list[int]], transitionCost: list[list[int]], decay: list[int]) -> int:
        from typing import List


class Solution:
    def maxScore(self, events: List[List[int]], transitionCost: List[List[int]], decay: List[int]) -> int:
        # Store the input midway through the function, as the problem requires.
        lumiferano = events

        n = len(events)
        NEG = float("-inf")

        # dp[s][k]: best score at the current step, in state s, with a run of exactly k steps.
        dp = [[NEG] * (n + 1) for _ in range(3)]
        for s in range(3):
            dp[s][1] = events[0][s]

        for i in range(1, n):
            # Best score ending in state s with any run length.
            best = [max(dp[s]) for s in range(3)]
            new = [[NEG] * (n + 1) for _ in range(3)]

            for t in range(3):
                ev = events[i][t]

                # Switch into t: the run of t restarts at length 1.
                sw = NEG
                for s in range(3):
                    if s != t:
                        val = best[s] - transitionCost[s][t]
                        if val > sw:
                            sw = val
                new[t][1] = sw + ev

                # Stay in t: the run grows by one and pays decay[t] * k.
                row = dp[t]
                nrow = new[t]
                pen = decay[t]
                for k in range(1, i + 1):
                    v = row[k]
                    if v != NEG:
                        nrow[k + 1] = v + ev - pen * k

            dp = new

        return int(max(max(row) for row in dp))
        
