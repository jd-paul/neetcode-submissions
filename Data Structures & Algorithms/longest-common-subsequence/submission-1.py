class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        self.text1, self.text2 = text1, text2
        self.memo = {} # k, v = tuple(), max value obtained at this point 

        return self.recurse(0, 0, 0)

    """
    At each recursion step, we have two choices: if the characters at the current
    indices of both strings match, we move both indices forward and extend the subsequence.

    Otherwise, we explore two paths by advancing one index at a time and recursively finding
    the longest subsequence. We return the maximum length between these two choices. This
    approach is exponential. Can you think of a way to optimize it?
    """

    def recurse(self, counter, i1: int, i2: int):
        if i1 >= len(self.text1) or i2 >= len(self.text2):
            return 0

        ch1, ch2 = self.text1[i1], self.text2[i2]

        tuple_check = tuple([counter, i1, i2])
        if tuple_check in self.memo:
            return self.memo[tuple_check]
        
        else: 
            if ch1 == ch2:
                self.memo[tuple_check] = 1 + self.recurse(counter+1, i1+1, i2+1)
                return self.memo[tuple_check]
        
        self.memo[tuple_check] = max(
            self.recurse(0, i1+1, i2),
            self.recurse(0, i1, i2+1)
        )
        return self.memo[tuple_check]