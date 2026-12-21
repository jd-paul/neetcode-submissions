class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        self.w1, self.w2 = word1, word2
        self.memo = {}

        return self.recurse(0, 0)
    
    def recurse(self, i: int, j: int):
        if j == len(self.w2) and i == len(self.w1):
            return 0
        elif i == len(self.w1):
            return len(self.w2) - j
        elif j == len(self.w2):
            return len(self.w1) - i

        tuple_key = tuple([i, j])
        if tuple_key in self.memo:
            return self.memo[tuple_key]

        a, b, c = None, None, None
        ch1, ch2 = self.w1[i], self.w2[j]
        if ch1 == ch2:
            return self.recurse(i+1, j+1)
        else:
            a = 1 + self.recurse(i, j+1) # insert
            b = 1 + self.recurse(i+1, j) # delete
            c = 1 + self.recurse(i+1, j+1) # replace

            self.memo[tuple_key] = min(a, b, c)
            return self.memo[tuple_key]