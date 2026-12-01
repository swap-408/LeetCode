class Solution:
    def reorganizeString(self, s: str) -> str:
        n = len(s)
        arr = ['']*n
        freq = Counter(s).most_common()
        if freq[0][1]>(n+1)//2: return ""
        j = 0
        for f in freq:
            for c in range(f[1]):
                if j>=n: j=1
                arr[j] = f[0]
                j += 2
        return "".join(arr)

