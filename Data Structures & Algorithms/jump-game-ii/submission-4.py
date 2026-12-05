class Solution:
    def jump(self, nums: List[int]) -> int:
        self.nums = nums
        # Go from reverse

        return self.recurse(len(nums)-1)

    """
    Input: nums = [1,2,0,1,0]
    """
    def recurse(self, index):
        if index <= 0:
            return 0
        
        # Iterate backwards from index.
        for i in range(0, index):
            curr = self.nums[i]
            if curr + i >= index:
                return 1 + self.recurse(i)
        
        return 1