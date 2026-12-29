#MY solution: time complexity O(n), I turn the array into a set to remove duplicates and have O(1) lookups, then 
#I check if the currect num has the element before it in the array, in whihc case it cant start a sequence and I skip it


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsSet = set(nums)
        longest = 0
        for num in numsSet:
            curr_longest = 0
            if num-1 in numsSet:
                continue
            else:
                while num in numsSet:
                    curr_longest += 1
                    num += 1

            longest = max(longest, curr_longest)
        return longest