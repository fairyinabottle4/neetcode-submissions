class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []

        char_map = {
            '2': ['a', 'b', 'c'],
            '3': ['d', 'e', 'f'],
            '4': ['g', 'h', 'i'],
            '5': ['j', 'k', 'l'],
            '6': ['m', 'n', 'o'],
            '7': ['p', 'q', 'r', 's'],
            '8': ['t', 'u', 'v'],
            '9': ['w', 'x', 'y', 'z']
        }

        # max length is dependent on the number of digits
        MAX_LEN = len(digits)

        res = []
        subset = []

        def helper(i): #i for selecting the number
            if len(subset) == MAX_LEN:
                print(len(subset))
                print(MAX_LEN)
                joinedString = "".join(subset)
                res.append(joinedString)
                return
            num = digits[i] 
            char_arr = char_map[num]
            for char in char_arr:
                subset.append(char)
                helper(i + 1)
                subset.pop()
            
        helper(0)
        return res
            
        