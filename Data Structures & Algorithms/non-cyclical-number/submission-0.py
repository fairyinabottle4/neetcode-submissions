class Solution:
    def isHappy(self, n: int) -> bool:
        alr_seen = set()
        str_num = str(n)
        acc = 0
        while acc != 1:
            for digit in str_num:
                acc = acc + (int(digit) ** 2)
            print(acc)
            if acc == 1:
                return True
            if acc not in alr_seen:
                alr_seen.add(acc)
            else: 
                return False
            str_num = str(acc)
            acc = 0

