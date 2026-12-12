class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        result = []
        subset = []
        sample = [1, 2, 3, 4, 5, 6, 7, 8, 9]

        def backtrack(i, k, subset, n):
            if len(subset) >= k:
                if sum(subset) == n:
                    result.append(subset.copy())
                return

            if i >= len(sample):          
                return

            # pick
            subset.append(sample[i])
            backtrack(i + 1, k, subset, n)
            subset.pop()

            # not pick
            backtrack(i + 1, k, subset, n)   

        backtrack(0, k, subset, n)
        return result