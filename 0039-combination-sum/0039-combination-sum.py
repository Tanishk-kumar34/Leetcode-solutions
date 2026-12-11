class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        result = []
        combinations = []

        def subsets(i,combinations,total):
            if total == target:
                result.append(combinations.copy())
                return
            
            if total > target or i >= len(candidates):
                return
            
            combinations.append(candidates[i])
            subsets( i , combinations , total + candidates[i] )
            combinations.pop()

            subsets( i+1 , combinations , total  )

            return result

        return subsets(0,combinations,0)
            




        