class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        rightmost = [0] * len(word)
        nextcons = len(word)

        for i in range(len(word)-1, -1, -1):
            rightmost[i] = nextcons
            if word[i] not in 'aeiou':
                nextcons = i

        low = 0
        high = 0
        setvow = {}
        conso = 0
        result = 0

        while high < len(word):
            if word[high] in 'aeiou':
                if word[high] in setvow:
                    setvow[word[high]] += 1
                else:
                    setvow[word[high]] = 1
            else:
                conso += 1

            while len(setvow) == 5 and conso >= k:
                if conso == k:
                    z = rightmost[high]
                    result += z - high

                if word[low] in 'aeiou':
                    setvow[word[low]] -= 1
                    if setvow[word[low]] == 0:
                        del setvow[word[low]]
                else:
                    conso -= 1

                low += 1

            high += 1

        return result