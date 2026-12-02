class Solution:
    def minimumLength(self, s: str) -> int:
        low = 0
        high = len(s) - 1

        def nextsteps(s, low, flag, high):
            count = 0
            if flag == 0:
                for p in range(low + 1, high + 1):
                    if s[low] == s[p]:
                        count += 1
                    else:
                        break
            else:
                for j in range(high - 1, low - 1, -1):
                    if s[high] == s[j]:
                        count += 1
                    else:
                        break
            return count

        while low < high:
            if s[low] == s[high]:
                left = nextsteps(s, low, 0, high)
                right = nextsteps(s, low, 1, high)  # Keep low and high in original order
                low += left + 1
                high -= right + 1
            else:
                break

        return max(0, high - low + 1)
