#My solution: time complexity O(n)
#water level at index  i is the min of highest to the left and right minus current height 
#and if the min is lower or equal than current, its 0


class Solution:
    def trap(self, height: list[int]) -> int:

        final = 0
        highest_left = 0
        highest_right_list = []
        curr_highest = height[-1]
        for i in range(len(height) - 1, -1, -1):
            if height[i] > curr_highest:
                curr_highest = height[i]
            highest_right_list.append(curr_highest)

        highest_right_list = highest_right_list[::-1]
        
        for i in range(len(height)):
            if i > 0:
                if height[i-1] > highest_left:
                    highest_left = height[i-1]
            

            if i >= len(height)-1:
                highest_right = None
            else:
                highest_right = highest_right_list[i]
            
            
                    

            if highest_right != None:
                if min(highest_left, highest_right) <= height[i]: 
                    water_level = 0
                else:
                    water_level = min(highest_left, highest_right) - height[i]
            
                final += water_level 
            

        return final

       