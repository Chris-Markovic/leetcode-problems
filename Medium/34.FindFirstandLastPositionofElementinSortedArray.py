#My solution O(log n), I use two binary searches for the left and right side to find the edges. For my first attempt I
#used a binary search to locate an occurence of the target, then probed to the left and right to find the edges, because
#I hadnt noticed the O(log n) restriction. After realizing my solution was O(n) because of the probing, I used this approach.


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        start = 0
        end = len(nums)-1
        best = [-1,-1]
        
        while start <= end:  #Searches the left side of the arry
            middle = (start + end)//2
            if nums[middle] == target:
                best[0] = middle
                end = middle - 1
            elif nums[middle] < target:
                start = middle + 1
            else:
                end = middle - 1
           
        start = 0
        end = len(nums)-1    

        while start <= end: #Searched the right side of the array
            middle = (start + end)//2
            if nums[middle] == target:
                best[1] = middle
                start = middle + 1
            elif nums[middle] < target:
                start = middle + 1
            else:
                end = middle - 1
        return best