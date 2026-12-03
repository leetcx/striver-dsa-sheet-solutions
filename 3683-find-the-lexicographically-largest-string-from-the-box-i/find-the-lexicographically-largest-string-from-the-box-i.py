class Solution:
    def answerString(self, word: str, numFriends: int) -> str:
        if numFriends == 1:
            return word

        n = len(word)
        limit = n - numFriends + 1

        start = 0

        for i in range(1, n):
            if word[i:] > word[start:]:
                start = i

        return word[start:start+limit]
                    