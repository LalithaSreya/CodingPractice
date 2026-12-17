class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        dp = [0]*(n+1)

        #case 1:
        dp[1]=nums[0]
        for i in range(2,n):
            pick = nums[i-1]+dp[i-2]
            skip = dp[i-1]
            dp[i]=max(pick,skip)
        res1 = dp[n-1]

        #case 2:
        dp[1]=0
        for i in range(2,n+1):
            pick = nums[i-1]+dp[i-2]
            skip = dp[i-1]
            dp[i]=max(pick,skip)
        res2 = dp[n]

        return max(res1,res2)


        