class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans = []
        n = len(nums)
        nums.sort()
        for fixed_index in range(0,n-2):
            if fixed_index > 0 and nums[fixed_index]==nums[fixed_index-1]:
                continue
            left = fixed_index+1
            right = n-1
            while left<right:
                curr_sum = nums[fixed_index]+ nums[left]+nums[right]
                if curr_sum == 0:
                    #found triplet
                    ans.append([nums[fixed_index],nums[left],nums[right]])
                    left+=1
                    right-=1
                    while left < right and nums[left]==nums[left-1]:
                        left+=1
                    while left < right and nums[right]==nums[right+1]:
                        right-=1
                elif curr_sum < 0:
                    #move the required pointer
                    left+=1
                else:
                    right-=1
        return ans


