#My solution: time complexity O(n * 2^n), I used the code from 39. and just added checks and skips for duplicates


class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        results = []
        combinations = [([], 0, 0)]   #the combination, its sum and index where the round starts

        while combinations:
            new_combinations = []
            for combo, total, start in combinations:
                for i in range(start, len(candidates)):
                    if i != start and candidates[i] == candidates[i-1]: #Checks if the curr num is different from the previous but only if its not the starting one
                        continue
                    new_total = total + candidates[i]
                    if new_total == target:
                       results.append(combo + [candidates[i]])
                    elif new_total > target:
                        break
                    else:
                        new_combinations.append((combo + [candidates[i]], new_total, i+1)) # i+1 doesnt allow the same num to be used twice
            combinations = new_combinations

        return results