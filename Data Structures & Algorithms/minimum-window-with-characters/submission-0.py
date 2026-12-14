class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "" :
            return ""
        l = 0
        window, tCount = {}, {}
        have = 0
        res = [-1,-1]
        resLen = float("infinity")

        for i in t :
            tCount[i] = tCount.get(i, 0) + 1
        
        need = len(tCount)

        for r in range(len(s)):
            c = s[r]
            window[c] = window.get(c, 0) + 1

            if c in tCount and window[c] == tCount[c]:
                have += 1

                while have == need :
                    # update result
                    if (r - l + 1) < resLen :
                        res = [l,r]
                        resLen = r - l + 1
                    # pop from left of our window
                    window[s[l]] -= 1

                    if s[l] in tCount and window[s[l]] < tCount[s[l]]:
                        have -= 1
                    l += 1
        l, r = res
        return s[l:r+1] if resLen != float("infinity") else ""
                    