class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        seen = {}
        for ele in nums:
            if ele in seen:
                return True
            else:
                seen[ele]=ele
        return False
        