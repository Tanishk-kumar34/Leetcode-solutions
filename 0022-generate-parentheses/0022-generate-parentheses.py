class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        if n == 1 :
            return ["()"]
        
        subset = []
        result = []
        
        def backtrack(opening , closing , subset):
            if len(subset) == n*2:
                result.append(subset)
                return
            
            if opening < n :
                backtrack( opening + 1, closing , subset+"(")
            
            if closing < opening : 
                backtrack( opening , closing +1 , subset + ")")
        
        backtrack(0,0,'')
        return result



        