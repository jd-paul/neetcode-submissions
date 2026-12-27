class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        index = 0

        while index < len(nums):
            i, v = index, nums[index]

            if v != val: # maintain
                nums[k] = nums[i]

                k += 1
                index += 1
            else:
                index += 1

            
        
        return k