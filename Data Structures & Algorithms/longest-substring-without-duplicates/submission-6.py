class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        out = 0
        charset = set()
        i =0
        for k in range(len(s)):
            while s[k] in charset:
                charset.remove(s[i])
                i+=1
            charset.add(s[k])
            out = max(out, len(charset))

        return out
        