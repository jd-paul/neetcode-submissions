class Solution:
    def canJump(self, nums: List[int]) -> bool:
        self.nums = nums
        # Go from reverse

        return self.recurse(len(nums)-1)

    """
    Input: nums = [1,2,0,1,0]
    """
    def recurse(self, index):
        if index <= 0:
            return True
        
        for i in range(index-1, -1, -1):
            curr = self.nums[i]
            if curr == 0:
                continue
            elif curr + i >= index:
                return self.recurse(i)
        
        return False