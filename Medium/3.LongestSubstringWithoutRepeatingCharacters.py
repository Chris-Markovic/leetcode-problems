#My solution: time complexity O(n) - dynamic sliding window approach

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        right = 0
        longest = 0
        seen = set()
        for i in range(len(s)):
            while right < len(s) and s[right] not in seen:
                seen.add(s[right])
                right += 1
            length = right - i
            if length > longest:
                longest = length
            seen.remove(s[i])
        return longest

solution = Solution()
print(solution.lengthOfLongestSubstring("abcaba"))

