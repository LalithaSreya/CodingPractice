class Solution:
    def isHappy(self, n: int) -> bool:
        
        def squares(num):
            total = 0
            while num:
                dig = num % 10
                total += dig**2
                num //= 10
            return total
    
        slow = n
        fast = n
        while True:
            slow = squares(slow)
            fast = squares(squares(fast))
            if slow == fast:
                break
        return slow==1
        