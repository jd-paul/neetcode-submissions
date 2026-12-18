class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        self.amount = amount
        self.coins = coins
        self.memo = {}

        return self.recurse(0, 0)
    
    def recurse(self, total, index):
        if index == len(self.coins) and total == self.amount:
            return 1
        elif total == self.amount:
            return 1
        elif index >= len(self.coins) or total >= self.amount:
            return 0

        a, b, c = 0, 0, 0
        curr = self.coins[index]

        tuple_a = tuple([total + curr, index])
        if tuple_a in self.memo:
            a = self.memo[tuple_a]
        else:
            a = self.recurse(total + curr, index) # Add current
            self.memo[tuple_a] = a
        
        tuple_c = tuple([total, index + 1])
        if tuple_c in self.memo:
            c = self.memo[tuple_c]
        else:
            c = self.recurse(total, index + 1) # Skip current and move forward
            self.memo[tuple_c] = c
        
        tuple_final = tuple([total, index])
        if tuple_final in self.memo:
            return self.memo[tuple_final]
        else:
            d = a + c
            self.memo[tuple_final] = d
            return self.memo[tuple_final]