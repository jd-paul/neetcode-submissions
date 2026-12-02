class Solution:
    def canJump(self, nums: List[int]) -> bool:
        self.nums = nums
        return self.recurse(len(nums)-1)
    # Recurse from the very end
    def recurse(self, index):
        if index <= 0:
            return True
        # elif index < 0:
        #     return False  
        
        for i in range(index-1, -1, -1):
            curr = self.nums[i]
            if i + curr >= index:
                return self.recurse(i)
        
        return False