class Solution:
    def countBits(self, n: int) -> List[int]:
        
        def helper(i):
            count = 0
            while i > 0:
                if (i % 2 == 1):
                    count += 1
                i = i >> 1
            print(count)
            return count

        res = [helper(i) for i in range(n + 1)]

        return res