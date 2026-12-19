class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # we use i to represent buying

        cache = [[None] * 2 for _ in range(len(prices))] # 2 bec True/False

        def helper(i, canBuy):
            if i >= len(prices):
                return 0
            
            if canBuy:
                # you either buy or dont buy
                if cache[i][0] is not None:
                    return cache[i][0]
                buy = -prices[i] + helper(i + 1, False) # buy
                dontBuy = helper(i + 1, canBuy) # dont buy
                buyDecision = max(buy, dontBuy)
                cache[i][0] = buyDecision
                return buyDecision
            else:
                # you either sell or dont sell
                if cache[i][1] is not None:
                    return cache[i][1]
                sell = prices[i] + helper(i + 2, True) # sell
                dontSell = helper(i + 1, canBuy) # dont sell
                sellDecision = max(sell, dontSell)
                cache[i][1] = sellDecision
                return sellDecision

        return helper(0, True)