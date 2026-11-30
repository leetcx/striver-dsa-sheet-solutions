class Solution:
    def reverseWords(self, s: str) -> str:
        firstpause = len(s)
        newstr = ""

        for i in range(len(s)-1, -1, -1):
            if s[i] == " ":
                if i + 1 < firstpause:
                    newstr += s[i+1:firstpause] + " "
                firstpause = i

        if firstpause > 0:
            newstr += s[:firstpause].strip()

        return newstr.strip()

