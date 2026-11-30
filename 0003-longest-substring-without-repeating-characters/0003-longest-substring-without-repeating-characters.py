class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        ans = 0
        lastSeen = {}
        left,right = 0,0
        while right < n:
            if s[right] in lastSeen:
                left = max(left,lastSeen[s[right]]+1)

            lastSeen[s[right]] = right
            currLength = right - left +1
            ans = max(ans,currLength)
            right+=1
        return ans