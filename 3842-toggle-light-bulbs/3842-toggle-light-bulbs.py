class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}

        for i in bulbs:
            if i not in freq:
                freq[i] = 1
            else:
                freq[i] += 1
        
        ans = []

        for i, j in freq.items():
            if j % 2 == 1:
                ans.append(i)
        
        return sorted(ans)