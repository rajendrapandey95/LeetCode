class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        parent = self.parent
        while parent[x] != x:
            parent[x] = x = parent[parent[x]]
        return x

    def union(self, x: int, y: int) -> None:
        x, y = self.find(x), self.find(y)
        if x == y:
            return
        if self.rank[x] < self.rank[y]:
            x, y = y, x
        self.parent[y] = x  
        if self.rank[x] == self.rank[y]:
            self.rank[x] += 1


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        dsu = DSU(len(s))
        for x, y in pairs:
            dsu.union(x, y)

        root = list(map(dsu.find, range(len(s)))) 
        letters = defaultdict(list)  
        for r, ch in zip(root, s):
            letters[r].append(ch)
        for chars in letters.values():
            chars.sort(reverse=True)  
        return ''.join(letters[r].pop() for r in root)
