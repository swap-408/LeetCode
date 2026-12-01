class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        v = {'a':-1,'e':-1,'i':-1,'o':-1,'u':-1}
        res = 0
        left = -1
        for i in range(len(word)):
            c = word[i]
            if c not in v:
                left = i
                continue
            v[c] = i
            
            m = min(v.values())
            res += max(0,m-left)

        return res
            