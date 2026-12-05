#My solution: time complexity O(n), I use a stack to track the longest run and move the base to the index right 
#before valid run if invalid

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack = [-1] #starting with -1 as a base
        longest = 0
        for i in range(len(s)):
            if s[i] == "(":
                stack.append(i)
            else:
                stack.pop(-1)
                if stack:
                    longest = max(longest, i-stack[-1])
                else:
                    stack.append(i)
        return longest
