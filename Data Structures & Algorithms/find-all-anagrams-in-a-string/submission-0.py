
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        left, right = 0, 0
        expected = [0]* 26
        window = [0] * 26
        n, m = len(s), len(p)
        out = []

        for ch in p:
            expected[ord(ch)- ord('a')]+=1
        # buit array for p
        while right<n:

            window[ord(s[right])-ord('a')]+=1                

            if right - left +1 == m:
                if window == expected:
                    out.append(left)
                window[ord(s[left])- ord('a')]-=1
                left +=1
            
            right+=1

        return out
            
