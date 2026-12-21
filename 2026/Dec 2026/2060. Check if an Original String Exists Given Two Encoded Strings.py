class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def numbers(s, i):  
            return [(k, int(s[i:k])) for k in range(i + 1, min(i + 3, len(s)) + 1) if s[i:k].isdigit()]

        @cache
        def solve(i, j, d):  
            if i == n1 and j == n2:
                return d == 0
            if i < n1 and s1[i].isdigit():
                return any(solve(k, j, d + v) for k, v in numbers(s1, i))
            if j < n2 and s2[j].isdigit():
                return any(solve(i, k, d - v) for k, v in numbers(s2, j))
            if d < 0:
                return i < n1 and solve(i + 1, j, d + 1)  
            if d > 0:
                return j < n2 and solve(i, j + 1, d - 1)
            return i < n1 and j < n2 and s1[i] == s2[j] and solve(i + 1, j + 1, 0)  

        return solve(0, 0, 0)
