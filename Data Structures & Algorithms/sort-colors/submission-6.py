class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        count_0, count_1, count_2 = 0, 0, 0
        
        for n in nums:
            if n == 0:
                count_0 += 1
            elif n == 1:
                count_1 += 1
            elif n == 2:
                count_2 += 1
        
        i = 0
        for color, count in enumerate([count_0, count_1, count_2]):
            for _ in range(count):
                nums[i] = color
                i += 1