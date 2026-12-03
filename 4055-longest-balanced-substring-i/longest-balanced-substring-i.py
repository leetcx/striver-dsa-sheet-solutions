class Solution:
    def longestBalanced(self, s: str) -> int:
        ans = 1

        for i in range(len(s)):
            set1 = {}

            for j in range(i, len(s)):
                set1[s[j]] = set1.get(s[j], 0) + 1

                if len(set(set1.values())) == 1:
                    ans = max(ans, j-i+1)

        return ans