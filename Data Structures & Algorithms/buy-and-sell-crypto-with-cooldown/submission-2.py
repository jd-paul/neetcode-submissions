class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        self.res = 0
        self.prices = prices
        self.memo = {}

        return self.recurse(0, False, 0)
    
    """
    You may buy and sell one NeetCoin multiple times with the following restrictions:

    After you sell your NeetCoin, you cannot buy another one on the next day
    (i.e., there is a cooldown period of one day).
    You may only own at most one NeetCoin at a time.
    """
    def recurse(self, index: int, have_coin: bool, prev: int) -> int:
        if index >= len(self.prices):
            return 0

        tuple_key = tuple([index, have_coin])

        if tuple_key in self.memo:
            return self.memo[tuple_key]

        curr = self.prices[index]
        a, b, c, d = 0, 0, 0, 0
        # four options
        # don't sell
        if have_coin:
            a = self.recurse(index+1, True, prev) # don't buy
        else:
            b = self.recurse(index+1, True, index) - curr # buy
            c = self.recurse(index+1, False, 0) # don't buy

        # sell
        if have_coin:
            d = self.recurse(index+2, False, 0) + curr

        self.memo[tuple_key] = max(a, b, c, d)
        return self.memo[tuple_key]