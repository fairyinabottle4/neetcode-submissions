class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            # extract the last bit
            bit = n & 1
            # shift the res to the left by 1 and append the bit. Bitwise or will always work since we initialise it to 0
            res = (res << 1) | bit
            # shift n to the right to expose the new last bit, and update the value of n
            n >>= 1
        return res