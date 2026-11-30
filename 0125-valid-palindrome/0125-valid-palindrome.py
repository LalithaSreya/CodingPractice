class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned = ""
        for ch in s:
            if ord(ch)>= 65 and ord(ch)<=90 or ord(ch)>= 97 and ord(ch)<=122 or  ord(ch)>= 48 and ord(ch)<= 57:
                cleaned+=ch
        left = 0
        right = len(cleaned)-1
        while left < right:
            if cleaned[left].lower() != cleaned[right].lower():
                return False
            left += 1
            right -= 1
        return True