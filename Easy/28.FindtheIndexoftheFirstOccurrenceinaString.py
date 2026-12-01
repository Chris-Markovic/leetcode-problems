#My solution: time complexity O(n*m) where n is the size of the hastack and m the size of the needle. 
#I use a static sliding window approach to search the haystack and find the needle, since its size is fixed


class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        window = len(needle)
        for i in range(len(haystack)-window+1):
            if haystack[i:i+window] == needle:
                return i
        return -1

