#My solution: time complxity O(n)
# (NeetCode 150)


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_s = {}
        counts_t = {}

        for char in s:
            if char in counts_s:
                counts_s[char] += 1
            else:
                counts_s[char] = 1

        for char in t:
            if char in counts_t:
                counts_t[char] += 1
            else:
                counts_t[char] = 1

        return counts_s == counts_t