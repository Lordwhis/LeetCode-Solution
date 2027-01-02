class Solution:
    def secondHighest(self, s: str) -> int:

        f_maxi = -1
        s_maxi = -1
        for i in s:

            if i.isdigit():

                if int(i) > int(f_maxi):
                    s_maxi = f_maxi
                    f_maxi = i
                
                elif int(i) > int(s_maxi) and int(i) != int(f_maxi):
                    s_maxi = int(i)
        
        return int(s_maxi)