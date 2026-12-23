class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        
        iSatisfied = False
        jSatisfied = False
        kSatisfied = False

        for i, j, k in triplets:
            if i > target[0] or j > target[1] or k > target[2]:
                continue
            
            if i == target[0]:
                iSatisfied = True
            
            if j == target[1]:
                jSatisfied = True
            
            if k == target[2]:
                kSatisfied = True
            
            if iSatisfied and jSatisfied and kSatisfied:
                return True
            
        return False