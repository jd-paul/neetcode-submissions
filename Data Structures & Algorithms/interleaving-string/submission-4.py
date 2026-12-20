class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        self.s1, self.s2, self.s3 = s1, s2, s3
        self.memo = {}

        if len(s1) + len(s2) != len(s3):
            return False
        
        return self.recurse(0, 0, "")
        
    
    def recurse(self, i1: int, i2: int, string: str):
        if i1 == len(self.s1) and i2 == len(self.s2):
            return string == self.s3

        tuple_key = tuple([i1, i2])

        if tuple_key in self.memo:
            return self.memo[tuple_key]

        # two choices
        a, b = False, False
        
        if i1 != len(self.s1):
            ch = self.s1[i1] 
            if ch == self.s3[i1+i2]:
                s1 = string + ch
                a = self.recurse(i1+1, i2, s1)
        
        if i2 != len(self.s2):
            ch = self.s2[i2] 
            if ch == self.s3[i1+i2]:
                s2 = string + ch
                b = self.recurse(i1, i2+1, s2)

        self.memo[tuple_key] = a or b
        return self.memo[tuple_key]