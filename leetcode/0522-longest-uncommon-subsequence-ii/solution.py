
class Solution:
    def findLUSlength(self, strs: List[str]) -> int:

        strs.sort(key=len, reverse=True)

        for i in range(len(strs)):
            uncommon = True

            for j in range(len(strs)):
                if i != j and self.check(strs[i], strs[j]):
                    uncommon = False
                    break

            if uncommon:
                return len(strs[i])

        return -1

    def check(self, a, b):
        k = 0

        for ch in b:
            if k < len(a) and a[k] == ch:
                k += 1

        return k == len(a)
