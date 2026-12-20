class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        

        mpp = {}

        for ch in word:
            mpp[ch] = mpp.get(ch,0)+1
        
        cnt = 0
        for i in range(len(chars)):

            if chars[i] in mpp:
                if mpp[chars[i]] >= limits[i]:
                    cnt+=limits[i]
                else:
                    cnt+=mpp[chars[i]]
        return cnt