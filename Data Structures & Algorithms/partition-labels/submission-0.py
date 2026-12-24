class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # char_dict contains the character mapped to the last index where it appears
        char_dict = {}
        for i in range(len(s)):
            char_dict[s[i]] = i
        
        size = 0
        end = 0
        res = []
        for i in range(len(s)):
            finalIndex = char_dict[s[i]]
            end = max(end, finalIndex)
            size += 1
            if i == end:
                res.append(size)
                size = 0
        return res