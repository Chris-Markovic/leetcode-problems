#My solution: time complxity O(n*m) where n is the input n and m is the lenght of the string at each pass


class Solution:
    def countAndSay(self, n: int) -> str:
        current = "1"
        for i in range(1,n):
            pointer = 0
            count = ""
            while pointer < len(current):
                number = 0
                curr = current[pointer]
                while pointer < len(current) and current[pointer] == curr:
                    number += 1
                    pointer += 1
                count += f"{number}{curr}"
            current = count
        
        return current

        

solution = Solution()
print(solution.countAndSay(5)) #111221