class Solution:
    def secondHighest(self, s: str) -> int:

        f_maxi = -1
        s_maxi = -1
        for i in s:

            if i.isdigit():
                digit = int(i)

                if digit > f_maxi:
                    s_maxi = f_maxi
                    f_maxi = digit
                
                elif digit > s_maxi and digit != f_maxi:
                    s_maxi = digit
        
        return s_maxi