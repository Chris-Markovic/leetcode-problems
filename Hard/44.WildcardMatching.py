#These are my solution and the solution required to pass the time and space limits in the task.


#My solution: Time complexity O(2^n), I used an inneficient solution

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        counter = 0
        
        for i in range(len(p)):
            if p[i] != "*" and p[i] != "?":
                if counter < len(s) and p[i] == s[counter]:
                    pass
                else:
                    return False
                counter += 1

            elif p[i] == "?":
                counter += 1
                
            elif p[i] == "*":
                for j in range(len(s)-counter+1):
                    if self.isMatch(s[counter+j:],p[i+1:]):
                        return True
                return False

        
        if counter == len(s):
            return True
        else:
            return False




#Required solution O(m+n): uses a table to remember, I wrote it using hints from AI
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        dp = [[False] * (len(p) + 1) for _ in range(len(s) + 1)]
        dp[0][0] = True

        for j in range(1, len(p) + 1):
            if p[j-1] == "*":
                dp[0][j] = dp[0][j-1]

        for i in range(1, len(s) + 1):
            for j in range(1, len(p) + 1):
                if p[j-1] == "*":
                    #* matches nothing or takes one more char (look up)
                    dp[i][j] = dp[i][j-1] or dp[i-1][j]
                elif p[j-1] == "?" or p[j-1] == s[i-1]:
                    #the chars match
                    dp[i][j] = dp[i-1][j-1]

        return dp[len(s)][len(p)]




