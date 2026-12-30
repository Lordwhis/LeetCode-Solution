class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}

        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
                
        ans = ""

        c = 0
        for i, j in freq.items():
            if j == 1:
                c += 1
            
                if c == k:
                    ans = i
        
        return ans