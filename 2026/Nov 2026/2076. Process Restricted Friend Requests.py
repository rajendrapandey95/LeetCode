class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(i):
            while parent[i] != i:
                parent[i] = i = parent[parent[i]]
            return i

        friends = [1 << i for i in range(n)] 
        banned = [0] * n  
        for x, y in restrictions:
            banned[x] |= 1 << y
            banned[y] |= 1 << x

        result = []
        for u, v in requests:
            u, v = find(u), find(v)
            ok = not friends[u] & banned[v]  
            if ok:
                parent[v] = u  
                friends[u] |= friends[v]
                banned[u] |= banned[v]
            result.append(ok)
        return result
