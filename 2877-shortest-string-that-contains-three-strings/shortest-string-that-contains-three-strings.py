class Solution:
    def minimumString(self, a: str, b: str, c: str) -> str:
        
        def merge(a,b):
            if b in a:
                return a
            for i in range(min(len(a),len(b)),0,-1):
                if a[-i:]==b[:i]:
                    return a+b[i:]
            return a+b
        res = a+b+c

        for x,y,z in permutations([a,b,c]):
            curr = merge(merge(x,y),z)
            if (len(curr),curr)<(len(res),res):
                res = curr
        return res