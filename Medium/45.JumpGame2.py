#My solution: time complexity O(n*k) where n is the len(nums) and k is the longest jump distance
#I used recursion to find the amount of jumps for each of the possible value in each position, and memoisation to keep it quicker


class Solution:
    def jump(self, nums: list[int], i:int = 0) -> int:
        if not hasattr(self, "map"): #Create the map if it doesnt exist yet
            self.map = {}

        if i >= len(nums)-1: #Base case, if the index is the last element or past it, the amount of jumps added is 0
            return 0

        else:
            choices = []
            if i in self.map:
                return self.map[i]
            else:
                for j in range(1,nums[i]+1):
                    choices.append(self.jump(nums,i+j))

            if not choices:
                self.map[i] = 10000
                return 10000
            
            jumps = 1 + min(choices)
            self.map[i] = 1 + min(choices)
            return jumps