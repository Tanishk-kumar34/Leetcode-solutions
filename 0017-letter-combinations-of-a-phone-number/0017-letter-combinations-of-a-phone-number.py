class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        record = {
            "1" : [""],
            "2" : [ "a" , "b" , "c" ],
            "3" : [ "d" , "e" , "f" ],
            "4" : [ "g" , "h" , "i" ],
            "5" : [ "j" , "k" , "l" ],
            "6" : [ "m" , "n" , "o" ],
            "7" : [ "p" , "q" , "r" , "s"],
            "8" : [ "t" , "u" , "v" ],
            "9" : [ "w" , "x" , "y" , "z"]
        }

        result = []

        def backtrack(index,subset):
            if index >= len(digits) :
                result.append("".join(subset))
                return

            for letter in record[digits[index]]:
                subset.append(letter)
                backtrack(index+1,subset)
                subset.pop()
        backtrack(0,[])
        return result
        