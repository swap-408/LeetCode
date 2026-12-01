class BrowserHistory:

    def __init__(self, homepage: str):
        self.bq = []
        self.fq  = []
        self.c = homepage

    def visit(self, url: str) -> None:
        self.bq.append(self.c)
        self.c = url
        self.fq.clear()
        #print(self.bq)
        #print(self.fq)

    def back(self, steps: int) -> str:
        bq = self.bq
        fq = self.fq
        while bq and steps>0:
            fq.append(self.c)
            self.c = bq.pop()
            steps -= 1
        return self.c

    def forward(self, steps: int) -> str:
        bq = self.bq
        fq = self.fq
        while fq and steps>0:
            bq.append(self.c)
            self.c = fq.pop()
            steps -= 1
        return self.c


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)