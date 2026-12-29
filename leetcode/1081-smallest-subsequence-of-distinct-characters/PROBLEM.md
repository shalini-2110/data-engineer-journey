# 1081. Smallest Subsequence of Distinct Characters

| Field | Value |
|---|---|
| Platform | LeetCode |
| Difficulty | Medium |
| Category | Python |
| Topics | String, Stack, Greedy, Monotonic Stack |
| Premium | No |
| Link | [Smallest Subsequence of Distinct Characters](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/) |

## Problem Statement

Given a string `s`, return *the* *lexicographically smallest* *subsequence* *of* `s` *that contains all the distinct characters of* `s` *exactly once*.

**Example 1:**

```
Input: s = "bcabc"
Output: "abc"
```

**Example 2:**

```
Input: s = "cbacdcbc"
Output: "acdb"
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

 **Note:** This question is the same as 316: [https://leetcode.com/problems/remove-duplicate-letters/](https://leetcode.com/problems/remove-duplicate-letters/)

## Hints

<details>
<summary>Hint 1</summary>

Greedily try to add one missing character. How to check if adding some character will not cause problems ? Use bit-masks to check whether you will be able to complete the sub-sequence if you add the character at some index i.

</details>
