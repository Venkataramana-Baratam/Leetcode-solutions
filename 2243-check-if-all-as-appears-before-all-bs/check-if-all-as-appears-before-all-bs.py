class Solution:
    def checkString(self, s: str) -> bool:
        a_ind = []
        b_ind = []

        for ch in range(len(s)):
            if s[ch] == 'a':
                a_ind.append(ch)
            else:
                b_ind.append(ch)

        if not b_ind:
            return True

        mini = min(b_ind)
        for i in range(len(a_ind)):
            if a_ind[i] > mini:
                return False

        return True