class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        v = {'a':-1,'e':-1,'i':-1,'o':-1,'u':-1}
        res = 0
        left = -1
        for i in range(len(word)):
            c = word[i]
            if c in v:
                v[c] = i
            else:
                v = {'a':-1,'e':-1,'i':-1,'o':-1,'u':-1}
                left = i
                continue
            m = min(v.values())
            if m==-1: continue
            res += (m-left)

        return res
            