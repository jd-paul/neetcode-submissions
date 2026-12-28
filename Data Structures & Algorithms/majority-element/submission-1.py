class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        N = len(nums)

        ch = ""
        acc = 0

        for i, v in enumerate(nums):
            if acc > 0:
                if v != ch:
                    acc -= 1
                else:
                    acc += 1

            elif acc == 0:
                ch = v
                acc += 1
        
        return ch