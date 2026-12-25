class Solution:
    def reverseWords(self, s: str) -> str:
        ans = ""
        n = len(s)
        i = 0
        while i < n:
            word = ""
            while i < n and s[i] != " ":
                word += s[i]
                i += 1
            if len(word) > 0:
                ans = word + " " + ans
            i += 1
        return ans.strip()