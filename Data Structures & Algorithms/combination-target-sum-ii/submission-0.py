class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        candidates.sort()
        res = []
        combi = []

        def helper(i):
            if sum(combi) == target:
                res.append(combi.copy())
                return

            if sum(combi) > target or i >= len(candidates):
                return

            combi.append(candidates[i])
            helper(i+1)
            potential_duplicate = candidates[i]
            while i < len(candidates) and candidates[i] == potential_duplicate:
                i += 1
            combi.pop()
            helper(i)



        helper(0)
        return res

        