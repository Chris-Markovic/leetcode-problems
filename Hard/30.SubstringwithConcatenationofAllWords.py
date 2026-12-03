#My solution: time complexity O(n*k*w) where n = len(s), k = number of words and w = word length (window)
#I first used an approach where I put the words into a remaining list where I checked for each iteration if it is still
#usable, but that approach was far too slow, so I used the Counter to make dictionaries for O(1) lookup speed


from collections import Counter

class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        results = []
        window = len(words[0])
        counts = Counter(words)
        for i in range(len(s)-(len(words)*window)+1):
            seen = Counter()
            correct = True
            i1 = i
            i2 = i+window
            for j in range(len(words)):
                current = s[i1:i2]
                if current in counts:
                    seen[current] += 1
                    if seen[current] > counts[current]: #Checks if the count in seen is larger than the actual count we have
                        correct = False
                        break
                else:
                    correct = False
                    break
                
                i1 += window
                i2 += window
            if correct:
                results.append(i)
        return results
