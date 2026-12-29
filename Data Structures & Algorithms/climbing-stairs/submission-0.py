class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}
        def dfs(current):
            if current == n:
                return 1
            if current > n:
                return 0
            if current in memo:
                return memo[current]
            climb = dfs(current+1) + dfs(current+2)
            memo[current] = climb

            return climb
                
        return dfs(0)