class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        self.goal = [m-1, n-1]
        self.memo = {} # Key, value = [x, y], and paths you can get from here
        return self.recurse(0, 0)
    
    def recurse(self, x: int, y: int):
        if [x, y] == self.goal:
            return 1
        
        elif x > self.goal[0] or y > self.goal[1]:
            return 0

        if tuple([x, y]) in self.memo:
            return self.memo[tuple([x, y])]
        else:
            self.memo[tuple([x, y])] = self.recurse(x + 1, y) + self.recurse(x, y + 1)
            return self.memo[tuple([x, y])]