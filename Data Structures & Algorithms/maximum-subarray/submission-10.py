class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        self.memo = {} # (index, total) = total achieved for that number
        self.nums = nums
        self.max_n = max(nums)
        self.res = -100000        
        self.dfs(0, 0)
        
        if self.res != 0:
            return self.res
        return self.max_n



    def dfs(self, index, total):
        self.res = max(total, self.res)
        if index == len(self.nums):
            self.memo[(index, total)] = total
            return total
        
        current = self.nums[index]
        
        # two cases
        a = (index, current) # skip and reset
        b = (index, total+current) # extend array
        case_1, case_2 = None, None

        if current > total + current:
            if a in self.memo:
                case_1 = self.memo[a]
            else:
                case_1 = self.dfs(index+1, current)
                self.memo[a] = case_1
            
            self.res = max(case_1, self.res)
            return case_1
        
        else:
            if b in self.memo:
                case_2 = self.memo[b]
            else:
                case_2 = self.dfs(index+1, total+current)
                self.memo[b] = case_2
            
            self.res = max(case_2, self.res)
            return case_2