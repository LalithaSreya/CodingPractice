class Solution:
    def compress(self, chars: list[str]) -> int:
        n = len(chars)
        idx = 0
        i = 0
        while i < n:
            count = 0
            curr_char = chars[i]
            while i < n and chars[i] == curr_char:
                count += 1
                i += 1
            if count == 1:
                chars[idx] = curr_char
                idx += 1
            else:
                chars[idx] = curr_char
                idx += 1

                string = str(count)
                for digit in string:
                    chars[idx] = digit
                    idx += 1

        return idx