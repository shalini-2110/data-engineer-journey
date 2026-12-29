class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        stack = []
        visited = set()

        for ch in s:

            count[ch] -= 1

            if ch in visited:
                continue

            while stack and ch < stack[-1] and count[stack[-1]] > 0:
                removed = stack.pop()
                visited.remove(removed)

            stack.append(ch)
            visited.add(ch)

        return "".join(stack)
        
