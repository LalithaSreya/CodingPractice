class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n = len(nums)
        threshold = len(nums)//2
        freq = {}
        for idx in nums:
            freq[idx] = freq.get(idx,0)+1
            if freq[idx]>threshold:
                return idx
                break
        return -1