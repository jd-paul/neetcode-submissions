class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        self.target = target
        self.memo = {}
        self.nums = nums

        return self.recurse(0, 0)

    
    def recurse(self, index, total):
        if index == len(self.nums) and total == self.target:
            return 1
        elif index == len(self.nums):
            return 0
        
        tuple_c = tuple([index, total])
        if tuple_c in self.memo:
            return self.memo[tuple_c]
        
        curr = self.nums[index]

        # two options
        tuple_a = tuple([index+1, total + curr])
        a = self.recurse(index+1, total + curr)

        tuple_b = tuple([index+1, total - curr])
        b = self.recurse(index+1, total - curr)

        
        self.memo[tuple_c] = a + b
        return self.memo[tuple_c]